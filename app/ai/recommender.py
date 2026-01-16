import numpy as np
from typing import List, Dict
from sklearn.metrics.pairwise import cosine_similarity
from app.models.event import Event
from app.models.user import User
from app.ai.embeddings import embed_text
from app.db.mongo import get_all_events, get_all_users

class RecommenderSystem:
    def __init__(self):
        self.events: List[Event] = []
        self.users: List[User] = []
        self.event_embeddings: Dict[str, np.ndarray] = {}
        self.is_ready = False

    def load_data(self):
        """Loads events and users from MongoDB."""
        try:
            # On récupère les données
            raw_events = get_all_events()
            raw_users = get_all_users()

            # On transforme en modèles Pydantic de manière résiliente
            self.events = []
            for e in raw_events:
                try:
                    self.events.append(Event(**e))
                except Exception as err:
                    print(f"Warning: Skipping invalid event {e.get('_id', 'unknown')}: {err}")

            self.users = []
            for u in raw_users:
                try:
                    # Fix common mongo/pydantic issues
                    if "_id" in u and "id" not in u:
                        u["id"] = str(u["_id"])
                    
                    if "name" not in u and "email" in u:
                        u["name"] = u["email"].split("@")[0]

                    self.users.append(User(**u))
                except Exception as err:
                    print(f"Warning: Skipping invalid user {u.get('_id', 'unknown')}: {err}")
            
            # CE PRINT EST CRUCIAL
            print(f"--- Final Check ---")
            print(f"Recommender.events count: {len(self.events)}")
            print(f"Recommender.users count: {len(self.users)}")
            
        except Exception as e:
            print(f"ERREUR CRITIQUE lors du mapping Pydantic : {e}")

    def precompute_embeddings(self):
        if not self.events: return
        print(f"Computing embeddings for {len(self.events)} events...")
        count = 0
        for i, event in enumerate(self.events):
            text = f"{event.title} {event.category} {event.description}"
            try:
                vec = embed_text(text)
                self.event_embeddings[event.id] = np.array(vec)
                count += 1
                if count % 5 == 0:
                    print(f"Processed {count}/{len(self.events)} events...")
            except Exception as e: 
                print(f"Failed to embed event {event.id}: {e}")
                continue
        self.is_ready = True
        print("Embedding computation complete.")

    def recommend_events(self, user_id: str, top_k=5):
        user = next((u for u in self.users if u.id == user_id), None)
        if not user or not user.liked_events:
            return self.events[:top_k]

        # Calcul du profil utilisateur
        liked_vecs = [self.event_embeddings[eid] for eid in user.liked_events if eid in self.event_embeddings]
        if not liked_vecs: return self.events[:top_k]
        
        user_prof = np.mean(liked_vecs, axis=0)
        
        # Comparaison
        results = []
        for event in self.events:
            if event.id in user.liked_events or event.id not in self.event_embeddings: continue
            sim = cosine_similarity([user_prof], [self.event_embeddings[event.id]])[0][0]
            results.append((sim, event))
        
        results.sort(key=lambda x: x[0], reverse=True)
        return [r[1] for r in results[:top_k]]

recommender = RecommenderSystem()
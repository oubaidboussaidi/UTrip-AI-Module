from pymongo import MongoClient
from typing import List, Dict, Any
from app.config import settings

# On initialise le client
client = MongoClient(settings.MONGO_URI, serverSelectionTimeoutMS=5000)

def _convert_id(doc: Dict[str, Any]) -> Dict[str, Any]:
    if doc and "_id" in doc:
        doc["id"] = str(doc["_id"])
        del doc["_id"]
    return doc

def get_all_users() -> List[Dict[str, Any]]:
    db = client[settings.DB_NAME]
    
    # DIAGNOSTIC
    all_collections = db.list_collection_names()
    print(f"--- DEBUG MONGO ---")
    print(f"Base de données cible : {settings.DB_NAME}")
    print(f"Collections trouvées : {all_collections}")
    
    # On force la lecture sur la collection 'users'
    cursor = db["users"].find({})
    users = [u for u in cursor]
    print(f"Nombre de documents bruts dans 'users' : {len(users)}")
    
    return [_convert_id(u) for u in users]

def get_all_events() -> List[Dict[str, Any]]:
    db = client[settings.DB_NAME]
    
    cursor = db["events"].find({})
    events = [e for e in cursor]
    print(f"Nombre de documents bruts dans 'events' : {len(events)}")
    
    return [_convert_id(e) for e in events]
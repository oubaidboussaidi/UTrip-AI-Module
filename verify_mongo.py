import sys
import os

# Add current directory to path so we can import app
sys.path.append(os.getcwd())

from app.ai.recommender import recommender
from app.db.mongo import get_db

def verify():
    print("--- Verifying MongoDB Connection ---")
    try:
        db = get_db()
        print(f"Connected to database: {db.name}")
        
        print("\n--- Verifying Data Loading ---")
        recommender.load_data()
        
        print(f"\nEvents loaded: {len(recommender.events)}")
        if len(recommender.events) > 0:
            print(f"Sample Event ID: {recommender.events[0].id} (Type: {type(recommender.events[0].id)})")
            
        print(f"Users loaded: {len(recommender.users)}")
        if len(recommender.users) > 0:
            print(f"Sample User ID: {recommender.users[0].id} (Type: {type(recommender.users[0].id)})")
            
        print("\n--- Verification Successful ---")
        
    except Exception as e:
        print(f"\n!!! Verification Failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    verify()

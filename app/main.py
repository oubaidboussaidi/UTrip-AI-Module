from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from pydantic import BaseModel
from app.ai.recommender import recommender


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Loading data...")
    recommender.load_data()
    print("Precomputing embeddings...")
    recommender.precompute_embeddings()
    print("Startup complete.")
    yield

app = FastAPI(lifespan=lifespan)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/recommend/{user_id}")
async def recommend(user_id: str):
    try:
        return recommender.recommend_events(user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
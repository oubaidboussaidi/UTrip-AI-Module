import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # --- DeepSeek ---
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    DEEPSEEK_BASE_URL = "https://api.deepseek.com"
    
    # --- Ollama ---
    OLLAMA_BASE_URL = "http://localhost:11434"
    OLLAMA_MODEL = "phi3"
    
    # --- MongoDB ---
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DB_NAME = "tourismplatform" # Vérifiez bien ce nom dans MongoDB Compass
    
    # --- App Settings ---
    MAX_INPUT_TOKENS = int(os.getenv("MAX_INPUT_TOKENS", 500))
    MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", 200))
    HOST = "127.0.0.1"
    PORT = 8000

settings = Config()
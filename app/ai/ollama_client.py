import requests
from app.config import settings

class OllamaClient:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL

    def is_available(self) -> bool:
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False

    def get_embedding(self, text: str) -> list:
        payload = {"model": self.model, "prompt": text}
        response = requests.post(f"{self.base_url}/api/embeddings", json=payload, timeout=15)
        response.raise_for_status()
        return response.json()["embedding"]

    def chat(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(f"{self.base_url}/api/generate", json=payload, timeout=30)
            response.raise_for_status()
            return response.json().get("response", "")
        except Exception as e:
            print(f"Ollama chat error: {e}")
            raise e
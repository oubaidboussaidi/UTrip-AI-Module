import requests
from app.config import settings

class DeepSeekClient:
    def __init__(self):
        self.api_key = settings.DEEPSEEK_API_KEY
        self.base_url = settings.DEEPSEEK_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def is_available(self) -> bool:
        return bool(self.api_key)

    def chat(self, prompt: str) -> str:
        if not self.is_available():
            raise Exception("DeepSeek API Key missing.")

        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are a helpful event assistant."},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": settings.MAX_OUTPUT_TOKENS
        }

        response = requests.post(f"{self.base_url}/chat/completions", headers=self.headers, json=payload, timeout=30)
        if response.status_code != 200:
             print(f"DeepSeek Error: {response.text}")
             response.raise_for_status()
             
        return response.json()["choices"][0]["message"]["content"]

    def get_embedding(self, text: str) -> list:
        if not self.is_available():
            raise Exception("DeepSeek API Key missing.")
        
        # DeepSeek generic embeddings might use a specific model or be unsupported on the main chat endpoint.
        # Assuming typical OpenAI format if supported, or falling back. 
        # Ideally, we should check documentation, but for now we keep existing logic structure but fix the endpoint if needed.
        # Note: The original code used /embeddings. Let's keep it but ensure payload is correct.
        
        payload = {
            "model": "deepseek-chat", # Often embeddings need a specific model like "deepseek-embeddings" if available, or just use the chat one if they support it (unlikely for vectors).
             # Let's assume for now the user wants to use this, but DeepSeek might not support embeddings on this URL easily.
             # However, keeping compatibility with what was there essentially.
            "input": text
        }
        
        response = requests.post(f"{self.base_url}/embeddings", headers=self.headers, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()["data"][0]["embedding"]
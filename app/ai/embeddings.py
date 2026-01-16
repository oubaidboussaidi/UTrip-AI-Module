from app.ai.deepseek_client import DeepSeekClient
from app.ai.ollama_client import OllamaClient

deepseek_client = DeepSeekClient()
ollama_client = OllamaClient()

def embed_text(text: str) -> list:
    # Prioritize Ollama to avoid DeepSeek costs/errors for embeddings which are locally feasible
    if ollama_client.is_available():
        return ollama_client.get_embedding(text)

    if deepseek_client.is_available():
        try:
            return deepseek_client.get_embedding(text)
        except Exception as e:
            print(f"DeepSeek embedding failed: {e}")
    
    raise Exception("No embedding service found.")
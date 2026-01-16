from app.ai.deepseek_client import DeepSeekClient
from app.ai.ollama_client import OllamaClient

deepseek = DeepSeekClient()
ollama = OllamaClient()

from app.ai.recommender import recommender

def generate_chat_response(prompt: str) -> str:
    """
    Generates a chat response.
    Prioritizes DeepSeek, falls back to Ollama.
    """
    # Inject context about the system
    event_count = len(recommender.events)
    
    # Simple RAG: Inject basic stats
    context = (
        f"Context: You are an assistant for a Tourism Platform. "
        f"There are currently {event_count} events in the database. "
        f"Answer the user's question based on this context if relevant."
    )
    
    full_prompt = f"{context}\n\nUser: {prompt}"

    if deepseek.is_available():
        try:
            return deepseek.chat(full_prompt)
        except Exception as e:
            print(f"DeepSeek chat failed, switching to fallback: {e}")
    
    if ollama.is_available():
        return ollama.chat(full_prompt)
        
    return "Error: AI service unavailable. Please check DeepSeek API key or ensure Ollama is running."

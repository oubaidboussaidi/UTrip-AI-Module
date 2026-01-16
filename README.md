# Event AI Microservice

A production-ready, independent Python AI microservice using FastAPI. This service provides an Event Recommendation Engine and a Chat Module, designed to be plug-and-play for any backend.

## Features

- **FastAPI Backend**: High-performance async API.
- **Dual-Mode AI**:
    - **Primary**: DeepSeek API (Chat & Embeddings).
    - **Fallback**: Ollama (Local Phi3 model) for offline capability.
- **Recommendation Engine**:
    - Hybrid system using Cosine Similarity on embeddings.
    - Filters by user role ("voyageur").
    - Personalized based on liked events.
- **Security**:
    - Token limits and truncation to prevent overuse.
    - Environment variable configuration.

## Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com/) (for fallback mode)
    - Run `ollama pull phi3` to download the model.

## Installation

1.  **Create a Virtual Environment**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configuration**:
    - Copy `.env.example` to `.env`.
    - Add your `DEEPSEEK_API_KEY` if available.
    - If no key is provided, the system automatically switches to Ollama mode.

## Running the Application

1.  **Start Ollama (if using fallback)**:
    ```bash
    ollama serve
    ```

2.  **Start the API**:
    ```bash
    uvicorn app.main:app --reload
    ```
    Or run directly:
    ```bash
    python -m app.main
    ```

3.  **Verify Startup**:
    You should see logs indicating the mode:
    ```
    Mode: DeepSeek API (Primary)
    # OR
    Mode: Ollama (Fallback)
    ```

## API Usage

### 1. Chat
**Endpoint**: `POST /chat`
**Body**:
```json
{
  "message": "Hello, can you recommend an event?"
}
```

### 2. Recommendations
**Endpoint**: `GET /recommend/{user_id}`
**Example**: `GET /recommend/u1`

- Returns top 5 events for user `u1`.
- Returns 400 Error if user is not a "voyageur".

## Integration Guide (Spring Boot / Node.js / Mobile)

This microservice exposes a standard REST API.
- **Spring Boot**: Use `RestTemplate` or `WebClient` to call `http://localhost:8000/recommend/{userId}`.
- **Mobile**: Fetch JSON directly from the endpoints.

## Project Structure

```
event_ai_module/
├── app/
│   ├── ai/             # AI Clients & Logic
│   ├── data/           # JSON Data Stores
│   ├── models/         # Pydantic Models
│   ├── main.py         # FastAPI Entry Point
│   └── config.py       # Configuration
├── .env                # Secrets (GitIgnored)
├── requirements.txt
└── README.md
```

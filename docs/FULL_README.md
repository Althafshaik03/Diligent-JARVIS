# Jarvis - Personal AI Assistant

A self-hosted AI assistant powered by LLaMA, featuring a React chatbot UI, FastAPI backend, and Pinecone vector database for knowledge management.

## Architecture

```
┌─────────────────────┐
│  React + TypeScript │  (Frontend - Port 5173)
└──────────┬──────────┘
           │ HTTP/WebSocket
           ↓
┌─────────────────────┐
│   FastAPI Backend   │  (Port 8000)
│  ┌───────────────┐  │
│  │  Chat Routes  │  │
│  │ Knowledge API │  │
│  └───────────────┘  │
└──────────┬──────────┘
           │
      ┌────┴────┐
      ↓         ↓
   ┌─────┐   ┌──────────┐
   │Ollama  │ Pinecone  │  (Cloud Vector DB)
   │(LLM)   │ (Premium) │
   └─────┘   └──────────┘
```

## Prerequisites

- Python 3.9+
- Node.js 16+
- Ollama (download from https://ollama.ai)

## Installation

### 1. Install Ollama & Download Model

```bash
# Download and install Ollama from https://ollama.ai

# Pull LLaMA model (this downloads the model)
ollama pull llama2

# Start Ollama server
ollama serve
```

Ollama will run on `http://localhost:11434` by default.

### 2. Setup Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run backend
python -m uvicorn app.main:app --reload
```

Backend runs on `http://localhost:8000`

### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs on `http://localhost:5173`

## Usage

1. Open http://localhost:5173 in your browser
2. Type a message and press Send
3. Click "📚 Knowledge" to add knowledge/documents
4. The AI will use knowledge base for context-aware responses

## API Endpoints

### Chat
- `POST /api/chat/message` - Send message and get AI response
- `GET /api/chat/health` - Check service status

### Knowledge
- `POST /api/knowledge/add` - Add knowledge to database
- `GET /api/knowledge/list` - List all knowledge
- `DELETE /api/knowledge/clear` - Clear knowledge base

## Configuration

Edit `backend/.env` to customize:
- `OLLAMA_BASE_URL` - Ollama server URL
- `LLM_MODEL` - Model to use (default: llama2)
- `PINECONE_API_KEY` - Your Pinecone API key
- `PINECONE_INDEX_NAME` - Pinecone index name
- `PINECONE_ENVIRONMENT` - Pinecone environment region
- `PINECONE_NAMESPACE` - Knowledge base namespace
- `CORS_ORIGINS` - Allowed frontend origins

## Storage & Vector Database

The system uses **Pinecone** - a cloud-native vector database for semantic search and knowledge retrieval. All knowledge is stored in your Pinecone account, enabling:

- Persistent storage across sessions
- Fast semantic similarity search
- Scalable knowledge base (up to millions of vectors)
- Easy knowledge sharing across instances

Your Pinecone API key is configured in `backend/.env`.

## Features

✅ Real-time chat with LLaMA  
✅ Knowledge base management with Pinecone  
✅ Fast semantic similarity search  
✅ Conversation history  
✅ Persistent cloud storage (Pinecone)  
✅ Responsive UI  
✅ Health monitoring  
✅ Scalable to millions of knowledge documents

## Troubleshooting

**"LLM service not running"** - Make sure Ollama is running with `ollama serve`

**"Backend connection refused"** - Check if FastAPI is running on port 8000

**"Slow responses"** - First inference is slow. Subsequent queries are faster.

**"Out of memory"** - Try smaller model: `ollama pull mistral`

## Project Structure

```
Diligent/
├── docs/
│   ├── README.md
│   ├── QUICKSTART.md
│   ├── PINECONE_SETUP.md
│   └── WINDOWS_SETUP.md
├── scripts/
│   ├── setup-admin.bat
│   ├── start-ollama.bat
│   ├── start-backend.bat
│   └── start-frontend.bat
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models/
│   │   └── main.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── api/
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Next Steps

- Add authentication
- Deploy to cloud
- Add more models
- Implement streaming responses
- Add conversation persistence
- Build admin dashboard

## License

MIT

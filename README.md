# Diligent JARVIS

A self-hosted AI assistant platform that combines the power of local language models with an intuitive interface for knowledge management and conversational AI.

## Overview

Diligent JARVIS is designed to provide a seamless experience for deploying and interacting with AI models locally. The system leverages Ollama for efficient model inference, FastAPI for robust backend services, and Pinecone for intelligent vector-based knowledge retrieval.

## Key Features

- **Local-First Architecture**: Run powerful AI models on your own infrastructure
- **Real-Time Chat Interface**: Modern React-based UI with responsive design
- **Knowledge Management**: Upload and query documents using semantic search
- **Vector Database Integration**: Pinecone-powered semantic understanding
- **RESTful API**: Comprehensive backend API for extensibility
- **Multi-Platform Support**: Windows, Linux, and macOS compatible

## System Architecture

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

- **Python**: 3.9 or higher
- **Node.js**: 16 or higher
- **Ollama**: Latest version (https://ollama.ai)
- **RAM**: Minimum 8GB recommended

## Quick Start

### Windows

1. Download and install [Ollama](https://ollama.ai)
2. Navigate to the `scripts` folder
3. Right-click `setup-admin.bat` and select "Run as Administrator"
4. Once setup completes, launch the services using the provided batch files:
   - `start-backend.bat`
   - `start-frontend.bat`
5. Open your browser to `http://localhost:5173`

### Linux & macOS

```bash
bash scripts/setup.sh
```

Then start the services:

```bash
bash scripts/start-backend.bat
bash scripts/start-frontend.bat
```

## Project Structure

```
.
├── backend/              # FastAPI application
│   ├── app/
│   │   ├── routes/       # API endpoints
│   │   ├── services/     # Business logic
│   │   └── models/       # Data models
│   └── requirements.txt
├── frontend/             # React application
│   ├── src/
│   │   ├── components/   # UI components
│   │   ├── api/          # API client
│   │   └── main.tsx
│   └── package.json
├── scripts/              # Setup and deployment scripts
├── docs/                 # Documentation and PRD
└── README.md
```

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```
PINECONE_API_KEY=your_api_key
PINECONE_ENVIRONMENT=your_environment
OLLAMA_BASE_URL=http://localhost:11434
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/chat` | POST | Send a message and receive a response |
| `/knowledge/upload` | POST | Upload documents for knowledge retrieval |
| `/knowledge/search` | GET | Search the knowledge base |

## Documentation

For detailed setup instructions, troubleshooting, and architectural documentation, refer to:

- [Full Documentation](docs/README.md)
- [Product Requirements](docs/PRD.md)
- [Setup Guide](docs/WINDOWS_SETUP.md)
- [Pinecone Configuration](docs/PINECONE_SETUP.md)

## Development

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m app.main
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Roadmap

- [ ] User authentication and session management
- [ ] Conversation persistence and history
- [ ] Additional model support
- [ ] Streaming responses
- [ ] Admin dashboard
- [ ] Cloud deployment templates
- [ ] Advanced vector search capabilities

## Troubleshooting

For common issues and solutions, see [Troubleshooting Guide](docs/README.md#troubleshooting).

## License

MIT

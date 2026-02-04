# Jarvis - Personal AI Assistant

A self-hosted AI assistant powered by LLaMA, featuring a React chatbot UI, FastAPI backend, and Pinecone vector database for knowledge management.

## 🚀 Quick Start

### Windows Users
1. Install Ollama: https://ollama.ai
2. Run: `scripts\setup-admin.bat`
3. Follow the on-screen instructions

# Jarvis — Technical Documentation (Clean)

This file provides a compact technical overview and links to detailed guides in the `docs/` folder.

Table of contents
- [Quickstart & Setup](QUICKSTART.md)
- [Windows Setup](WINDOWS_SETUP.md)
- [Pinecone Setup](PINECONE_SETUP.md)
- [Product Requirements (PRD)](PRD.md)

Key components
- `backend/` — FastAPI application exposing chat and knowledge endpoints.
- `frontend/` — React + TypeScript UI (Vite).
- `scripts/` — Setup and run scripts (hidden, not checked into git by default).

Developer notes
- Default backend port: `8000`.
- Frontend dev port: `5173`.
- Ollama (local LLM) base URL: `http://localhost:11434`.
- Pinecone is used for vector storage; configure credentials in `backend/.env`.

For full examples, API references, and troubleshooting, open the other files in `docs/`.
┌─────────────────────┐

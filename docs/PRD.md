# Product Requirements Document (PRD)

## Project: Jarvis — Personal AI Assistant

### Owner
- Shaik (project lead)

### Summary
Jarvis is a self-hosted personal AI assistant for knowledge retrieval and contextual Q&A. It uses a self-hosted LLM (via Ollama), a vector database (Pinecone) for storage and retrieval, and a web-based conversational UI.

### Objectives
- Provide quick, contextual answers based on user-provided documents.
- Keep user data private by supporting self-hosting.
- Enable a simple, responsive chat interface for non-technical users.

### Success Metrics
- MVP: Inference latency ≤ 5s for small models on local machine.
- Accurate retrieval: ≥ 80% of queries reference a relevant knowledge source when available.
- UX: New users can add knowledge and get a meaningful answer within 10 minutes.
- Reliability: 99% uptime for backend in local/dev environment (within practical limits).

### Target Users
- Individual developers and researchers who want a private assistant.
- Small teams looking to convert docs into a searchable assistant.
- Power users who prefer local LLMs for privacy/control.

### Use Cases
1. Ask a question using knowledge uploaded as documents.
2. Upload a new document, then immediately query for its content.
3. Maintain multiple named knowledge namespaces (future feature).
4. Export/import knowledge between instances (future feature).

### MVP Scope (Must-Have)
- Local LLM integration (Ollama) with a clear setup path.
- Pinecone-backed vector store for embeddings and retrieval.
- REST API: `/api/chat/message`, `/api/knowledge/add`, `/api/knowledge/list`, `/api/knowledge/clear`.
- Web UI: chat interface, conversation history, knowledge upload panel.
- Health check endpoint and status indicator in UI.
- Scripts for local setup (Windows + Linux/macOS).

### Non-MVP (Nice-to-Have)
- Authentication + multi-user support.
- Streaming responses from LLM to UI.
- Attachment parsing (PDF, DOCX) and chunking.
- Namespaces and multi-index management.
- Persistent conversation storage per user.
- Admin dashboard for index stats and usage.

### UX / UI Requirements
- Minimalist chat layout with clear affordances: message input, send, loading state.
- Knowledge panel modal with paste/upload and metadata.
- Status indicator to show backend/LLM connectivity.
- Responsive layout for desktop and tablet.

### Technical Requirements
- Backend: Python + FastAPI (async), run on local machine.
- LLM: Ollama managed local server; support model selection via `.env`.
- Vector DB: Pinecone (cloud) integration; option to swap to local Chroma for offline usage.
- Frontend: React + TypeScript + Vite.

### API Specification (MVP)
- POST `/api/chat/message`
  - Body: `{query: string, conversation_history: [{role, content}]}`
  - Response: `{response: string, sources: [string], conversation_history: [...]}`
- POST `/api/knowledge/add`
  - Body: `{text: string, metadata?: object}`
  - Response: `{success: bool, message: string}`
- GET `/api/knowledge/list`
  - Response: `{count: number, knowledge: [{id, text, metadata}]}`
- DELETE `/api/knowledge/clear`
  - Response: `{success: bool, message: string}`

### Data & Embeddings
- Embeddings should be 384-dimensional (model-dependent).
- Store metadata: original text, source, timestamp.
- Ensure ability to delete namespace or subset of vectors.

### Security & Privacy
- Never commit `backend/.env` to version control.
- Recommend local-only operation for privacy; Pinecone is optional (cloud storage).
- Provide guidance for storing API keys securely (environment variables, secrets manager).

### Performance & Scalability
- For MVP, optimize for modest datasets (≤ 50k vectors).
- Use Pinecone for scalable production; provide Chroma fallback for offline use.

### Rollout Plan
1. MVP release: core features + setup scripts (0-2 weeks).
2. User testing + bug fixes (week 3).
3. Add streaming & file parsing (weeks 4-6).

### Acceptance Criteria
- User can run setup scripts and start Ollama, backend, and frontend locally.
- User can add knowledge and retrieve relevant answers referencing the added knowledge.
- Health checks return expected status; UI shows connectivity.

### Open Questions
- Should we provide a hosted optional service for Pinecone-like storage for non-technical users?
- What authentication flow is acceptable for teams (SSO vs API keys)?

### Appendix
- Links: Pinecone docs, Ollama docs, FastAPI docs

from fastapi import APIRouter, HTTPException
from typing import List
from app.models.chat import ChatRequest, ChatResponse, Message
from app.services.llm_service import LLMService
from app.services.vector_db import VectorDB

router = APIRouter(prefix="/api/chat", tags=["chat"])

llm_service = LLMService()
vector_db = VectorDB()


@router.post("/message", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """Send a message and get AI response"""
    try:
        # Check if LLM is available
        if not llm_service.check_connection():
            raise HTTPException(
                status_code=503,
                detail="LLM service (Ollama) is not running. Please start Ollama first."
            )
        
        # Search for relevant knowledge
        similar_docs = vector_db.search_similar(request.query, top_k=3)
        context = "\n".join([doc for doc, _ in similar_docs]) if similar_docs else ""
        
        # Build conversation context
        conversation = "\n".join([
            f"{msg.role.upper()}: {msg.content}"
            for msg in request.conversation_history
        ])
        
        full_prompt = f"""You are Jarvis, a helpful AI assistant. Be concise and helpful.

{f"Previous conversation: {conversation}" if conversation else ""}

{f"Knowledge base: {context}" if context else ""}

User: {request.query}
Assistant:"""
        
        # Generate response
        response = llm_service.generate_response(full_prompt)
        
        # Update conversation history
        updated_history = request.conversation_history + [
            Message(role="user", content=request.query),
            Message(role="assistant", content=response)
        ]
        
        # Extract sources from similar docs
        sources = [doc[:100] + "..." for doc, _ in similar_docs] if similar_docs else []
        
        return ChatResponse(
            response=response,
            sources=sources,
            conversation_history=updated_history
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Check if all services are running"""
    llm_ready = llm_service.check_connection()
    return {
        "status": "ok" if llm_ready else "warning",
        "llm_service": "running" if llm_ready else "not_running",
        "vector_db": "ready"
    }

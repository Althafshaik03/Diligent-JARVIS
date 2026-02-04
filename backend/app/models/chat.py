from pydantic import BaseModel
from typing import List, Optional


class Message(BaseModel):
    """Single chat message"""
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    """Chat request from client"""
    query: str
    conversation_history: Optional[List[Message]] = []


class ChatResponse(BaseModel):
    """Chat response to client"""
    response: str
    sources: Optional[List[str]] = []
    conversation_history: List[Message]


class KnowledgeRequest(BaseModel):
    """Request to add knowledge"""
    text: str
    metadata: Optional[dict] = {}


class KnowledgeResponse(BaseModel):
    """Response for knowledge ingestion"""
    success: bool
    message: str

from fastapi import APIRouter, HTTPException
from app.models.chat import KnowledgeRequest, KnowledgeResponse
from app.services.vector_db import VectorDB

router = APIRouter(prefix="/api/knowledge", tags=["knowledge"])

vector_db = VectorDB()


@router.post("/add", response_model=KnowledgeResponse)
async def add_knowledge(request: KnowledgeRequest):
    """Add knowledge to the vector database"""
    try:
        if not request.text or len(request.text.strip()) == 0:
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        doc_id = vector_db.add_knowledge(request.text, request.metadata)
        
        return KnowledgeResponse(
            success=True,
            message=f"Knowledge added successfully with ID: {doc_id}"
        )
    except HTTPException:
        raise
    except Exception as e:
        return KnowledgeResponse(
            success=False,
            message=f"Error adding knowledge: {str(e)}"
        )


@router.get("/list")
async def list_knowledge():
    """List all stored knowledge"""
    try:
        knowledge = vector_db.get_all_knowledge()
        return {
            "count": len(knowledge),
            "knowledge": knowledge
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/clear")
async def clear_knowledge():
    """Clear all knowledge"""
    try:
        success = vector_db.clear_knowledge()
        return {
            "success": success,
            "message": "Knowledge base cleared successfully" if success else "Failed to clear knowledge"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

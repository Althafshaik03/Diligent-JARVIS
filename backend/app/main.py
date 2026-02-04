from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from app.routes import chat, knowledge

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Jarvis AI Assistant",
    description="Self-hosted personal AI assistant powered by LLaMA",
    version="1.0.0"
)

# CORS middleware
origins = os.getenv("CORS_ORIGINS", '["http://localhost:5173"]')
import json
try:
    origins_list = json.loads(origins)
except:
    origins_list = ["http://localhost:5173", "http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router)
app.include_router(knowledge.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Jarvis AI Assistant",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/docs")
async def get_docs():
    """OpenAPI docs endpoint"""
    return {"docs_url": "/docs", "redoc_url": "/redoc"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

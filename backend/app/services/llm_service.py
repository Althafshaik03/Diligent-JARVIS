import os
import httpx
from typing import List, Dict
import json


class LLMService:
    """Service for interacting with Ollama LLM"""
    
    def __init__(self):
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = os.getenv("LLM_MODEL", "llama2")
        self.client = httpx.Client()
    
    def generate_response(self, prompt: str, context: str = "") -> str:
        """Generate response from LLM"""
        try:
            full_prompt = f"Context: {context}\n\nQuery: {prompt}" if context else prompt
            
            response = self.client.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": full_prompt,
                    "stream": False
                },
                timeout=60.0
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("response", "").strip()
            else:
                return "Error: Could not generate response"
        except Exception as e:
            print(f"Error generating response: {str(e)}")
            return f"Error: {str(e)}"
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text using Ollama"""
        try:
            response = self.client.post(
                f"{self.base_url}/api/embeddings",
                json={
                    "model": self.model,
                    "prompt": text
                },
                timeout=30.0
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("embedding", [])
            else:
                return []
        except Exception as e:
            print(f"Error generating embedding: {str(e)}")
            return []
    
    def check_connection(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = self.client.get(f"{self.base_url}/api/tags", timeout=5.0)
            return response.status_code == 200
        except:
            return False

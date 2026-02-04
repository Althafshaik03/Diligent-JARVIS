import os
import pinecone
from typing import List, Dict, Tuple
from app.services.llm_service import LLMService


class VectorDB:
    """Service for managing Pinecone vector database"""
    
    def __init__(self):
        # Initialize Pinecone
        api_key = os.getenv("PINECONE_API_KEY")
        environment = os.getenv("PINECONE_ENVIRONMENT", "us-east-1")
        index_name = os.getenv("PINECONE_INDEX_NAME", "jarvis-knowledge")
        namespace = os.getenv("PINECONE_NAMESPACE", "default")
        
        if not api_key:
            raise ValueError("PINECONE_API_KEY not found in environment variables")
        
        # Initialize Pinecone
        pinecone.init(api_key=api_key, environment=environment)
        
        # Get or create index
        self.index_name = index_name
        self.namespace = namespace
        self.index = pinecone.Index(index_name)
        self.llm_service = LLMService()
        
        print(f"✅ Connected to Pinecone index: {index_name}")
    
    def add_knowledge(self, text: str, metadata: dict = None) -> str:
        """Add text to Pinecone vector database"""
        try:
            # Generate embedding for the text
            embedding = self._get_embedding(text)
            
            if not embedding:
                raise ValueError("Failed to generate embedding")
            
            # Create document ID
            doc_id = f"doc_{self.index.describe_index_stats()['total_vector_count']}"
            
            # Prepare metadata
            meta = metadata or {}
            meta["text"] = text
            meta["timestamp"] = __import__("time").time()
            
            # Upsert to Pinecone
            self.index.upsert(
                vectors=[(doc_id, embedding, meta)],
                namespace=self.namespace
            )
            
            return doc_id
        except Exception as e:
            print(f"Error adding knowledge to Pinecone: {str(e)}")
            raise
    
    def search_similar(self, query_text: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """Search for similar documents in Pinecone"""
        try:
            # Generate embedding for query
            query_embedding = self._get_embedding(query_text)
            
            if not query_embedding:
                print("Failed to generate query embedding")
                return []
            
            # Search in Pinecone
            results = self.index.query(
                vector=query_embedding,
                top_k=top_k,
                namespace=self.namespace,
                include_metadata=True
            )
            
            # Format results
            similar_docs = []
            for match in results.get("matches", []):
                text = match.get("metadata", {}).get("text", "")
                score = match.get("score", 0)
                similar_docs.append((text, score))
            
            return similar_docs
        except Exception as e:
            print(f"Error searching Pinecone: {str(e)}")
            return []
    
    def get_all_knowledge(self) -> List[Dict]:
        """Get all stored knowledge from Pinecone"""
        try:
            # Fetch all vectors from namespace
            results = self.index.query(
                vector=[0] * 384,  # Dummy vector for fetching
                top_k=10000,
                namespace=self.namespace,
                include_metadata=True
            )
            
            knowledge = []
            for match in results.get("matches", []):
                metadata = match.get("metadata", {})
                knowledge.append({
                    "id": match.get("id"),
                    "text": metadata.get("text", ""),
                    "metadata": metadata
                })
            
            return knowledge
        except Exception as e:
            print(f"Error retrieving knowledge from Pinecone: {str(e)}")
            return []
    
    def clear_knowledge(self) -> bool:
        """Clear all knowledge from Pinecone namespace"""
        try:
            # Delete all vectors in namespace
            self.index.delete(delete_all=True, namespace=self.namespace)
            print(f"✅ Cleared all knowledge from namespace: {self.namespace}")
            return True
        except Exception as e:
            print(f"Error clearing Pinecone namespace: {str(e)}")
            return False
    
    def _get_embedding(self, text: str) -> List[float]:
        """Generate embedding using Ollama"""
        if not text or len(text.strip()) == 0:
            return []
        
        embedding = self.llm_service.generate_embedding(text)
        return embedding if embedding else []

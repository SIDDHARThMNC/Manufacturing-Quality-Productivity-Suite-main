"""Retrieval-Augmented Generation (RAG) service for document search."""
import os
import logging
from typing import List, Dict, Any
from pathlib import Path

logger = logging.getLogger(__name__)


class RAGService:
    """RAG service for retrieving manufacturing knowledge."""
    
    def __init__(self, documents_path: str = "data/documents"):
        """
        Initialize RAG service.
        
        Args:
            documents_path: Path to documents directory
        """
        self.documents_path = documents_path
        self.documents = {}
        self.load_documents()
    
    def load_documents(self):
        """Load documents from disk."""
        if not os.path.exists(self.documents_path):
            logger.warning(f"Documents path not found: {self.documents_path}")
            return
        
        for filename in os.listdir(self.documents_path):
            if filename.endswith(".txt"):
                filepath = os.path.join(self.documents_path, filename)
                try:
                    with open(filepath, 'r') as f:
                        self.documents[filename] = f.read()
                    logger.info(f"Loaded document: {filename}")
                except Exception as e:
                    logger.error(f"Error loading {filename}: {str(e)}")
    
    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Search documents for relevant information.
        
        Args:
            query: Search query
            top_k: Number of results to return
        
        Returns:
            List of relevant documents
        """
        results = []
        
        query_words = set(query.lower().split())
        
        for doc_name, content in self.documents.items():
            # Simple keyword matching
            matches = sum(1 for word in query_words if word in content.lower())
            
            if matches > 0:
                results.append({
                    'document': doc_name,
                    'relevance': matches,
                    'snippet': content[:200] + "..."
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x['relevance'], reverse=True)
        
        return results[:top_k]
    
    def get_context(self, query: str) -> str:
        """
        Get context for agent reasoning.
        
        Args:
            query: Query string
        
        Returns:
            Concatenated relevant documents
        """
        results = self.search(query, top_k=5)
        context = "\n\n".join([
            f"From {r['document']}:\n{r['snippet']}"
            for r in results
        ])
        return context if context else "No relevant documents found."

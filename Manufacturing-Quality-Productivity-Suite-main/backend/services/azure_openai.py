"""Azure OpenAI service integration."""
import os
import logging
from typing import Optional
from openai import AzureOpenAI

logger = logging.getLogger(__name__)


class AzureOpenAIService:
    """Service for Azure OpenAI integration."""
    
    def __init__(
        self,
        endpoint: Optional[str] = None,
        key: Optional[str] = None,
        deployment: Optional[str] = None
    ):
        """
        Initialize Azure OpenAI service.
        
        Args:
            endpoint: Azure OpenAI endpoint
            key: Azure OpenAI API key
            deployment: Deployment name
        """
        self.endpoint = endpoint or os.getenv("AZURE_OPENAI_ENDPOINT", "")
        self.key = key or os.getenv("AZURE_OPENAI_KEY", "")
        self.deployment = deployment or os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4")
        
        if self.endpoint and self.key:
            self.client = AzureOpenAI(
                api_key=self.key,
                api_version="2024-02-15-preview",
                azure_endpoint=self.endpoint
            )
        else:
            logger.warning("Azure OpenAI credentials not configured")
            self.client = None
    
    def generate_response(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 500
    ) -> Optional[str]:
        """
        Generate response using Azure OpenAI.
        
        Args:
            prompt: Input prompt
            temperature: Temperature for generation
            max_tokens: Maximum tokens in response
        
        Returns:
            Generated response or None if not configured
        """
        if not self.client:
            logger.warning("Azure OpenAI client not initialized")
            return None
        
        try:
            response = self.client.chat.completions.create(
                model=self.deployment,
                messages=[
                    {"role": "system", "content": "You are a manufacturing quality expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return None
    
    def get_embeddings(self, text: str) -> Optional[list]:
        """
        Get embeddings for text.
        
        Args:
            text: Input text
        
        Returns:
            Embeddings vector or None
        """
        if not self.client:
            return None
        
        try:
            # Note: This would require embedding deployment
            # For now, returning mock implementation
            return [0.1] * 1536  # Typical embedding dimension
        except Exception as e:
            logger.error(f"Error getting embeddings: {str(e)}")
            return None


# Global service instance
azure_openai_service = AzureOpenAIService()

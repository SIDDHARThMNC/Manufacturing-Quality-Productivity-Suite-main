"""Azure Key Vault configuration."""
import os
import logging
from typing import Optional
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

logger = logging.getLogger(__name__)


class KeyVaultConfig:
    """Azure Key Vault configuration and secrets management."""
    
    def __init__(self, vault_url: Optional[str] = None):
        """
        Initialize Key Vault client.
        
        Args:
            vault_url: Azure Key Vault URL
        """
        self.vault_url = vault_url or os.getenv("AZURE_KEYVAULT_URL", "")
        self.client = None
        
        if self.vault_url:
            try:
                credential = DefaultAzureCredential()
                self.client = SecretClient(vault_url=self.vault_url, credential=credential)
                logger.info("Key Vault client initialized successfully")
            except Exception as e:
                logger.warning(f"Failed to initialize Key Vault client: {str(e)}")
    
    def get_secret(self, secret_name: str) -> Optional[str]:
        """
        Retrieve secret from Key Vault.
        
        Args:
            secret_name: Name of secret
        
        Returns:
            Secret value or None
        """
        if not self.client:
            logger.warning("Key Vault client not available")
            return None
        
        try:
            secret = self.client.get_secret(secret_name)
            return secret.value
        except Exception as e:
            logger.error(f"Error retrieving secret {secret_name}: {str(e)}")
            return None
    
    def set_secret(self, secret_name: str, secret_value: str) -> bool:
        """
        Set secret in Key Vault.
        
        Args:
            secret_name: Name of secret
            secret_value: Secret value
        
        Returns:
            Success status
        """
        if not self.client:
            logger.warning("Key Vault client not available")
            return False
        
        try:
            self.client.set_secret(secret_name, secret_value)
            logger.info(f"Secret {secret_name} set successfully")
            return True
        except Exception as e:
            logger.error(f"Error setting secret {secret_name}: {str(e)}")
            return False


# Global Key Vault instance
keyvault = KeyVaultConfig()

"""Azure AI Foundry configuration."""
import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class AIFoundryConfig:
    """Azure AI Foundry configuration."""
    
    def __init__(self):
        """Initialize AI Foundry config."""
        self.project_name = os.getenv("AZURE_AI_PROJECT_NAME", "manufacturing-quality-ai")
        self.project_id = os.getenv("AZURE_AI_PROJECT_ID", "")
        self.hub_id = os.getenv("AZURE_AI_HUB_ID", "")
        self.resource_group = os.getenv("AZURE_RESOURCE_GROUP", "")
        self.subscription_id = os.getenv("AZURE_SUBSCRIPTION_ID", "")
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            'project_name': self.project_name,
            'project_id': self.project_id,
            'hub_id': self.hub_id,
            'resource_group': self.resource_group,
            'subscription_id': self.subscription_id
        }


class DeploymentConfig:
    """Deployment configuration for Azure."""
    
    DEPLOYMENT_TARGETS = {
        'web_app': {
            'type': 'Azure Web App',
            'sku': 'Standard S1',
            'runtime': 'PYTHON|3.11'
        },
        'container_app': {
            'type': 'Azure Container Apps',
            'cpu': '0.5',
            'memory': '1Gi'
        },
        'app_service': {
            'type': 'Azure App Service',
            'plan': 'Premium P1V2'
        }
    }
    
    @staticmethod
    def get_deployment_config(target: str = 'web_app') -> dict:
        """Get deployment configuration."""
        return DeploymentConfig.DEPLOYMENT_TARGETS.get(
            target,
            DeploymentConfig.DEPLOYMENT_TARGETS['web_app']
        )

"""Agent interaction routes."""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List
import logging

router = APIRouter(prefix="/api/agents", tags=["Agent Interaction"])
logger = logging.getLogger(__name__)


class ProductionEventData(BaseModel):
    """Production event data for agent processing."""
    machine_id: str
    timestamp: str
    temperature_celsius: float
    pressure_bar: float
    vibration_level: float
    production_speed_percent: float
    defect_rate_percent: float
    defect_type: str
    power_consumption_kwh: float
    equipment_age_days: int
    last_maintenance_days_ago: int
    quality_score: float


class AgentQueryRequest(BaseModel):
    """Request for agent interaction."""
    query: str
    context: Dict[str, Any] = {}
    agent_type: str = "general"  # general, analyst, maintenance, quality


@router.post("/process-event")
async def process_production_event(event: ProductionEventData):
    """
    Process production event with multi-agent system.
    
    Args:
        event: Production event data
    
    Returns:
        Agent responses and recommendations
    """
    try:
        # Simulated multi-agent processing
        response = {
            'status': 'success',
            'machine_id': event.machine_id,
            'timestamp': event.timestamp,
            'agent_responses': {
                'data_analyst': {
                    'agent': 'DataAnalystAgent',
                    'insights': [
                        'Defect rate is within acceptable range',
                        'Production speed slightly below target'
                    ]
                },
                'maintenance_expert': {
                    'agent': 'MaintenanceExpertAgent',
                    'recommendations': [
                        'Continue normal operation',
                        'Schedule routine maintenance in 45 days'
                    ],
                    'urgency': 'low'
                },
                'quality_control': {
                    'agent': 'QualityControlAgent',
                    'quality_score': event.quality_score,
                    'status': 'good' if event.quality_score > 90 else 'acceptable'
                }
            }
        }
        
        return response
    except Exception as e:
        logger.error(f"Error processing event: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/query")
async def query_agents(request: AgentQueryRequest):
    """
    Query agent system.
    
    Args:
        request: Agent query
    
    Returns:
        Agent response
    """
    try:
        # Simulated agent response
        response = {
            'status': 'success',
            'query': request.query,
            'agent_type': request.agent_type,
            'response': f'Based on current manufacturing data and {request.agent_type} expertise: ' \
                       f'The system is operating normally with optimal metrics.',
            'confidence': 0.92,
            'sources': ['production_data', 'maintenance_logs', 'quality_metrics']
        }
        
        return response
    except Exception as e:
        logger.error(f"Error querying agents: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/status")
async def agents_status():
    """Get status of all agents."""
    return {
        'status': 'operational',
        'agents': {
            'DataAnalystAgent': 'active',
            'MaintenanceExpertAgent': 'active',
            'QualityControlAgent': 'active'
        },
        'total_agents': 3,
        'mcp_enabled': True
    }


@router.post("/mcp-message")
async def send_mcp_message(message: Dict[str, Any]):
    """
    Send Model Context Protocol message.
    
    Args:
        message: MCP message
    
    Returns:
        Message processing result
    """
    try:
        return {
            'status': 'success',
            'message_id': 'msg_12345',
            'received': True,
            'processed_by': message.get('recipient', 'orchestrator')
        }
    except Exception as e:
        logger.error(f"Error sending MCP message: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

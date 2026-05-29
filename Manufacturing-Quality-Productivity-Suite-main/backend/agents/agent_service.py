"""Multi-agent orchestration system."""
import logging
from typing import Dict, List, Any
from backend.rag.rag_service import RAGService

logger = logging.getLogger(__name__)


class DataAnalystAgent:
    """Analyzes manufacturing data and provides insights."""
    
    def __init__(self, rag_service: RAGService = None):
        """
        Initialize Data Analyst Agent.
        
        Args:
            rag_service: RAG service for retrieving context
        """
        self.name = "DataAnalystAgent"
        self.rag_service = rag_service or RAGService()
    
    def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze production data.
        
        Args:
            data: Production metrics
        
        Returns:
            Analysis results
        """
        analysis = {
            'agent': self.name,
            'status': 'success',
            'insights': []
        }
        
        # Check defect rate
        if data.get('defect_rate_percent', 0) > 5:
            analysis['insights'].append({
                'severity': 'high',
                'message': f"High defect rate detected: {data['defect_rate_percent']}%"
            })
        
        # Check production speed
        speed = data.get('production_speed_percent', 100)
        if speed < 80:
            analysis['insights'].append({
                'severity': 'medium',
                'message': f"Production speed below target: {speed}%"
            })
        
        # Get contextual information
        context_query = f"defect rate {data.get('defect_type', 'unknown')}"
        context = self.rag_service.search(context_query, top_k=2)
        analysis['context'] = context
        
        return analysis


class MaintenanceExpertAgent:
    """Provides maintenance recommendations."""
    
    def __init__(self, rag_service: RAGService = None):
        """
        Initialize Maintenance Expert Agent.
        
        Args:
            rag_service: RAG service for retrieving context
        """
        self.name = "MaintenanceExpertAgent"
        self.rag_service = rag_service or RAGService()
    
    def recommend(self, equipment_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Provide maintenance recommendations.
        
        Args:
            equipment_data: Equipment metrics
        
        Returns:
            Recommendations
        """
        recommendations = {
            'agent': self.name,
            'status': 'success',
            'actions': [],
            'urgency': 'low'
        }
        
        vibration = equipment_data.get('vibration_level', 0)
        age_days = equipment_data.get('equipment_age_days', 0)
        last_maint_days = equipment_data.get('last_maintenance_days_ago', 0)
        
        # Maintenance urgency logic
        if vibration > 10:
            recommendations['urgency'] = 'critical'
            recommendations['actions'].append("Immediate vibration inspection required")
        elif last_maint_days > 60:
            recommendations['urgency'] = 'high'
            recommendations['actions'].append("Schedule preventive maintenance")
        elif age_days > 365:
            recommendations['urgency'] = 'medium'
            recommendations['actions'].append("Plan for routine maintenance")
        
        # Get maintenance context
        context = self.rag_service.search("maintenance procedures", top_k=2)
        recommendations['context'] = context
        
        return recommendations


class QualityControlAgent:
    """Monitors quality metrics and alerts."""
    
    def __init__(self, rag_service: RAGService = None):
        """
        Initialize Quality Control Agent.
        
        Args:
            rag_service: RAG service for retrieving context
        """
        self.name = "QualityControlAgent"
        self.rag_service = rag_service or RAGService()
    
    def assess_quality(self, quality_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess quality metrics.
        
        Args:
            quality_data: Quality metrics
        
        Returns:
            Quality assessment
        """
        assessment = {
            'agent': self.name,
            'status': 'success',
            'quality_score': quality_data.get('quality_score', 0),
            'alerts': [],
            'recommendations': []
        }
        
        score = quality_data.get('quality_score', 0)
        
        if score < 90:
            assessment['alerts'].append({
                'level': 'warning',
                'message': f"Quality score below target: {score}%"
            })
            assessment['recommendations'].append("Review production parameters")
        
        # Get quality standards
        context = self.rag_service.search("quality standards", top_k=2)
        assessment['context'] = context
        
        return assessment


class AgentOrchestrator:
    """Orchestrates multiple agents."""
    
    def __init__(self):
        """Initialize orchestrator with all agents."""
        self.rag_service = RAGService()
        self.data_analyst = DataAnalystAgent(self.rag_service)
        self.maintenance_expert = MaintenanceExpertAgent(self.rag_service)
        self.quality_control = QualityControlAgent(self.rag_service)
    
    def process_production_event(self, event_data: Dict[str, Any]) -> Dict[str, List]:
        """
        Process production event with multiple agents.
        
        Args:
            event_data: Production event data
        
        Returns:
            Aggregated agent responses
        """
        results = {
            'data_analysis': self.data_analyst.analyze(event_data),
            'maintenance_recommendations': self.maintenance_expert.recommend(event_data),
            'quality_assessment': self.quality_control.assess_quality(event_data)
        }
        
        logger.info(f"Orchestrator processed event from {event_data.get('machine_id', 'unknown')}")
        
        return results

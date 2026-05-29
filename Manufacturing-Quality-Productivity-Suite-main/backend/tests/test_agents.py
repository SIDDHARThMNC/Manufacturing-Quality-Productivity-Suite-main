"""Tests for agent functionality."""
import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.agents.agent_service import AgentOrchestrator


@pytest.fixture
def client():
    """FastAPI test client."""
    return TestClient(app)


@pytest.fixture
def orchestrator():
    """Agent orchestrator."""
    return AgentOrchestrator()


def test_agents_status(client):
    """Test agents status endpoint."""
    response = client.get("/api/agents/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "operational"
    assert data["total_agents"] == 3


def test_process_production_event(client, sample_production_data):
    """Test production event processing."""
    response = client.post("/api/agents/process-event", json=sample_production_data)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "agent_responses" in data


def test_query_agents(client):
    """Test agent query."""
    query_data = {
        "query": "What is the production status?",
        "agent_type": "analyst"
    }
    response = client.post("/api/agents/query", json=query_data)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "response" in data


def test_mcp_message(client):
    """Test MCP message sending."""
    message = {
        "type": "request",
        "sender": "DataAnalystAgent",
        "recipient": "MaintenanceExpertAgent",
        "content": "What maintenance is needed?"
    }
    response = client.post("/api/agents/mcp-message", json=message)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"


def test_orchestrator_processing(orchestrator, sample_production_data):
    """Test agent orchestrator."""
    results = orchestrator.process_production_event(sample_production_data)
    assert "data_analysis" in results
    assert "maintenance_recommendations" in results
    assert "quality_assessment" in results

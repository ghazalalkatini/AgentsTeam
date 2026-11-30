from fastapi.testclient import TestClient
from backend.api import app


client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_agents_match_markdown_registry():
    response = client.get("/api/agents")
    assert response.status_code == 200
    agents = response.json()
    assert {agent["phase"] for agent in agents} == {"A", "B", "C", "D"}

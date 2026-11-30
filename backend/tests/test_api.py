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
    assert {agent["name"] for agent in agents} == {
        "brief-to-design-analysis",
        "Space Planning Workflow",
        "moodboard-prompt-generator",
        "interior-design-analyzer",
    }
    assert all(agent["instructions"] for agent in agents)

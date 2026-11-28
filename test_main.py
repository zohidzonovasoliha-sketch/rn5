from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_docs_available():
    response = client.get("/docs")
    assert response.status_code == 200


def test_graphql_query():
    response = client.post("/graphql", json={"query": "{ items { id title price } }"})
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert len(data["data"]["items"]) > 0

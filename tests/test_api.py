
from fastapi.testclient import TestClient
from app.main import app


# Fake language model for testing
class FakeLLMClient:

    def generate(self, prompt):
        return "A valid passport and visa are required."


# Create a test client
client = TestClient(app)


def test_ask_endpoint(monkeypatch):

    # Replace the real Ollama client with our fake client
    monkeypatch.setattr(
        "app.main.client",
        FakeLLMClient()
    )

    response = client.post(
        "/ask",
        json={
            "question": "What documents does a foreign visitor need to enter the UAE?"
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["answer"] == "A valid passport and visa are required."
    assert len(result["sources"]) > 0

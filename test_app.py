from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hobby to Business Evaluator API is running. POST /evaluate to start."}

def test_evaluate():
    response = client.post("/evaluate")
    assert response.status_code == 200
    data = response.json()

    # Check structure
    assert "responses" in data
    assert "best_performer" in data
    assert "summary" in data

    # Check providers
    providers = [r["provider_name"] for r in data["responses"]]
    assert "OpenAI" in providers
    assert "Anthropic" in providers

    # Check if data is parsed (since we are likely using mocks)
    for resp in data["responses"]:
        if resp["parsed_idea"]:
            assert "idea_name" in resp["parsed_idea"]
            assert "clarity_score" in resp["parsed_idea"]

if __name__ == "__main__":
    test_root()
    test_evaluate()
    print("All tests passed!")

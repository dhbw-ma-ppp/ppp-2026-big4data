import pytest
from puzzle_selection.puzzle_selection import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_get_puzzle_by_id(client):
    response = client.get("/puzzles/bXC9Y")
    assert response.status_code == 200
    data = response.get_json()
    assert data["PuzzleId"] == "bXC9Y"

def test_get_puzzle_not_found(client):
    response = client.get("/puzzles/doesnotexist")
    assert response.status_code == 404
    assert response.get_json() == {"error": "not found"}

def test_invalid_difficulty(client):
    response = client.get("/puzzles?difficulty=impossible")
    assert response.status_code == 400

def test_difficulty_range(client):
    response = client.get("/puzzles?difficulty=easy")
    assert response.status_code == 200
    assert response.get_json()["Rating"] <= 1199

def test_theme_filter(client):
    response = client.get("/puzzles?difficulty=medium&theme=fork")
    if response.status_code == 200:
        assert "fork" in response.get_json()["Themes"]
    else:
        assert response.status_code == 404
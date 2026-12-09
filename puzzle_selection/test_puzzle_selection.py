import pytest
from main import create_app


@pytest.fixture
def client():
    app = create_app()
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


def test_invalid_difficulty(client):
    response = client.get("/puzzles?difficulty=impossible")
    assert response.status_code == 400


def test_invalid_theme(client):
    response = client.get("/puzzles?theme=doesnotexist")
    assert response.status_code == 404


def test_difficulty_range(client):
    response = client.get("/puzzles?difficulty=easy")
    assert response.status_code == 200
    assert response.get_json()["Rating"] <= 1199

    response = client.get("/puzzles?difficulty=medium")
    assert response.status_code == 200
    assert response.get_json()["Rating"] >= 1200 and response.get_json()["Rating"] <= 1799

    response = client.get("/puzzles?difficulty=hard")
    assert response.status_code == 200
    assert response.get_json()["Rating"] >= 1800 and response.get_json()["Rating"] <= 4000


def test_theme_filter(client):
    response = client.get("/puzzles?theme=fork")
    assert response.status_code == 200
    assert "fork" in response.get_json()["Themes"]

    response = client.get("/puzzles?theme=crushing")
    assert response.status_code == 200
    assert "crushing" in response.get_json()["Themes"]


def test_theme_and_difficulty(client):
    response = client.get("/puzzles?difficulty=hard&theme=mate")
    assert response.status_code == 200
    assert response.get_json()["Rating"] >= 1800 and response.get_json()["Rating"] <= 4000
    assert "mate" in response.get_json()["Themes"]

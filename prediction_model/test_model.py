import pytest
from prediction_model.model_flask import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_post_predict(client):
    response = client.post(
        "/predict",
        data={"n_moves": 4, "themes": ["fork", "middlegame"]},
    )

    assert response.status_code == 200
    assert response.get_json() == "easy"

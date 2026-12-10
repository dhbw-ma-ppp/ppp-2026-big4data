import pandas as pd
import pytest
from prediction_model.model import make_features, predict_difficulty

from main import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_post_predict(client):
    response = client.post(
        "/predict",
        data={"n_moves": 4, "themes": ["fork", "middlegame"]},
    )

    assert response.status_code == 200
    assert response.get_json() in ("easy", "medium", "hard")


def test_post_predict_no_themes(client):
    response = client.post("/predict", data={"n_moves": 3})

    assert response.status_code == 200
    assert response.get_json() in ("easy", "medium", "hard")


def test_make_features():
    features = make_features(pd.Series([["fork", "endgame"], ["fork"]]), pd.Series([4, 2]))

    assert list(features["fork"]) == [1, 1]
    assert list(features["endgame"]) == [1, 0]
    assert list(features["number_of_moves"]) == [4, 2]


def test_predict_unknown_theme():
    assert predict_difficulty(["notATheme"], 3) in ("easy", "medium", "hard")


def test_model_beats_baseline():
    # test model is only traiend when this test runs
    from prediction_model.baseline_comparison import (
        baseline,
        compare_to_baseline,
        predict_with_test_model,
        test_puzzles,
    )

    sample = test_puzzles.sample(1000, random_state=1)
    model_accuracy, baseline_accuracy = compare_to_baseline(
        predict_with_test_model, baseline, sample
    )

    assert model_accuracy > baseline_accuracy

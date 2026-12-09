import pickle
from pathlib import Path

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

from read_data.reading_data import DATA_FILE, load_puzzle_data
from puzzle_selection.rating_to_difficulty import rating_to_difficulty

FULL_DATA = Path(__file__).parent / "lichess_db_puzzle.csv"
SAMPLE_SIZE = 50_000
MODEL_FILE = Path(__file__).parent / "trained_model.pkl"

if FULL_DATA.exists():
    puzzles = load_puzzle_data(FULL_DATA, SAMPLE_SIZE)
else:
    puzzles = load_puzzle_data(DATA_FILE, SAMPLE_SIZE)


def make_features(themes, number_of_moves):
    """Turns puzzles into a table of numbers the model can learn from."""

    # str.get_dummies() splits text at "|" and makes one column for every
    # different value it finds: 1 if a row contains that value, otherwise 0.
    features = themes.str.join("|").str.get_dummies()
    features["number_of_moves"] = number_of_moves
    return features


def train_model(puzzles, depth=3):
    """Trains a decision tree that predicts the difficulty of a puzzle
    from its number of moves and its themes."""
    features = make_features(puzzles["Themes"], puzzles["Moves"].str.len())
    labels = puzzles["Rating"].apply(rating_to_difficulty)

    tree = DecisionTreeClassifier(max_depth=depth, random_state=1)
    tree.fit(features, labels)
    return tree


if MODEL_FILE.exists():
    with open(MODEL_FILE, "rb") as file:
        trained_model = pickle.load(file)
else:
    trained_model = train_model(puzzles)
    with open(MODEL_FILE, "wb") as file:
        pickle.dump(trained_model, file)


def predict_difficulty(themes, number_of_moves, model=trained_model):
    """Returns the predicted difficulty ("easy", "medium" or "hard") of one puzzle."""
    features = make_features(pd.Series([themes]), pd.Series([number_of_moves]))

    # reindex() gives a table exactly the columns you list, in that order: columns that are missing are added (filled with fill_value),
    # feature_names_in_ holds the column names of the table the model was trained with, in the same order.
    features = features.reindex(columns=model.feature_names_in_, fill_value=0)

    return model.predict(features)[0]

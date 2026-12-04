from pathlib import Path

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

from read_data.reading_data import DATA_FILE, load_puzzle_data

FULL_DATA = Path(__file__).parent / "lichess_db_puzzle.csv"
SAMPLE_SIZE = 50_000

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


def rating_to_difficulty(rating):
    """Turns a puzzle rating into "easy", "medium" or "hard"."""
    if rating < 1200:
        return "easy"
    elif rating < 1800:
        return "medium"
    else:
        return "hard"


def train_model(puzzles, depth=3):
    """Trains a decision tree that predicts the difficulty of a puzzle
    from its number of moves and its themes."""
    features = make_features(puzzles["Themes"], puzzles["Moves"].str.len())
    labels = puzzles["Rating"].apply(rating_to_difficulty)

    tree = DecisionTreeClassifier(max_depth=depth, random_state=1)
    tree.fit(features, labels)
    return tree


trained_model = train_model(puzzles)


def predict_difficulty(themes, number_of_moves):
    """Returns the predicted difficulty ("easy", "medium" or "hard") of one puzzle."""
    features = make_features(pd.Series([themes]), pd.Series([number_of_moves]))

    # reindex() gives a table exactly the columns you list, in that order: columns that are missing are added (filled with fill_value),
    # feature_names_in_ holds the column names of the table the model was trained with, in the same order.
    features = features.reindex(columns=trained_model.feature_names_in_, fill_value=0)

    return trained_model.predict(features)[0]

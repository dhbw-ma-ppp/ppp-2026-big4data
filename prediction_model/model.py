from read_data.reading_data import load_puzzle_data
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

from pathlib import Path

FULL_DATA = Path(__file__).parent / "lichess_db_puzzle.csv"
SAMPLE_SIZE = 5_000
COLUMNS = ["Rating", "Moves", "Themes"]

puzzles = load_puzzle_data(FULL_DATA, SAMPLE_SIZE)[COLUMNS]

def get_features(puzzles):
    features = pd.DataFrame(index=puzzles.index)
    features["number_of_moves"] = puzzles["Moves"].str.len()

    mlb = MultiLabelBinarizer()
    theme_matrix = mlb.fit_transform(puzzles["Themes"])

    themes = pd.DataFrame(
        theme_matrix,
        columns=[f"theme_{t}" for t in mlb.classes_],
        index=puzzles.index,
    ).astype("int8")

    features = pd.concat([features, themes], axis=1)

    return features

def train_model(puzzles):
    features = get_features(puzzles)


    bins = [0, 1199, 1799, 5000]
    labels = ["easy", "medium", "hard"]
    label = pd.cut(puzzles["Rating"], bins=bins, labels=labels)

    train_features, test_features, train_label, test_label = train_test_split(features, label)

    tree = DecisionTreeClassifier(max_depth=3, random_state=1)
    tree.fit(train_features, train_label)
    predictions = tree.predict(test_features)
    print("Accuracy:", accuracy_score(test_label, predictions))

train_model(puzzles)
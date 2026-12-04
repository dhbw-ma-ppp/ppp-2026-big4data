from read_data.reading_data import load_puzzle_data
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import pandas as pd

from pathlib import Path

FULL_DATA = Path(__file__).parent / "lichess_db_puzzle.csv"
SAMPLE_SIZE = 50_000
COLUMNS = ["Rating", "Moves", "Themes"]

puzzles = load_puzzle_data(FULL_DATA, SAMPLE_SIZE)[COLUMNS]

def get_features(puzzles, mlb):
    features = pd.DataFrame(index=puzzles.index)
    features["number_of_moves"] = puzzles["Moves"].str.len()

    themes = pd.DataFrame(
        mlb.transform(puzzles["Themes"]),
        columns=[f"theme_{t}" for t in mlb.classes_],
        index=puzzles.index,
    ).astype("int8")

    return pd.concat([features, themes], axis=1)


def train_model(puzzles):
    mlb = MultiLabelBinarizer()
    mlb.fit(puzzles["Themes"])

    features = get_features(puzzles, mlb)
    label = pd.cut(puzzles["Rating"], bins=[-1, 1199, 1799, 4000],
                   labels=["easy", "medium", "hard"])

    train_features, test_features, train_label, test_label = train_test_split(
        features, label, test_size=0.2, random_state=1, stratify=label
    )

    tree = DecisionTreeClassifier(max_depth=3, random_state=1)
    tree.fit(train_features, train_label)

    # baseline = test_label.value_counts(normalize=True).max()
    # accuracy = accuracy_score(test_label, tree.predict(test_features))
    # print(f"Accuracy: {accuracy:.3f}, baseline: {baseline:.3f}")

    return tree, mlb


def predict_difficulty(themes, number_of_moves):
    tree, mlb = train_model(puzzles)
    puzzle = pd.DataFrame({"Themes": [themes], "Moves": [[None] * number_of_moves]})
    return tree.predict(get_features(puzzle, mlb))[0]



print(predict_difficulty(["fork", "middlegame"], 4))

import pandas as pd

from pathlib import Path

DATA_FILE = Path(__file__).parent / "puzzles_small.csv"
COLUMNS = [
    "PuzzleId",
    "FEN",
    "Moves",
    "Rating",
    "RatingDeviation",
    "Popularity",
    "NbPlays",
    "Themes",
    "OpeningTags",
]


def load_puzzle_data(path):
    puzzle_data = pd.read_csv(path, sep=",", skipinitialspace=True, usecols=COLUMNS)

    puzzle_data["Themes"] = puzzle_data["Themes"].str.split()
    puzzle_data["OpeningTags"] = puzzle_data["OpeningTags"].str.split()

    return puzzle_data


if __name__ == "__main__":
    print(load_puzzle_data(DATA_FILE))

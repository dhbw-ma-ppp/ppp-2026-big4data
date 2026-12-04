from flask import Flask, jsonify, request
from read_data.reading_data import load_puzzle_data, DATA_FILE

DIFFICULTY_RANGES = {
    "easy": (0, 1199),
    "medium": (1200,1799),
    "hard":(1800, 4000),
}

MAX_DEVIATION = 100

app = Flask(__name__)
puzzles = load_puzzle_data(DATA_FILE)

@app.get("/puzzles/<puzzle_id>")
def get_puzzle_by_id(puzzle_id):
    row = puzzles[puzzles["PuzzleId"] == puzzle_id]
    if row.empty:
        return jsonify(error="not found"), 404
    return jsonify(row.iloc[0].to_dict())

@app.get("/puzzles")
def get_puzzle_theme_difficulty():
    difficulty = request.args.get("difficulty", "easy")
    theme = request.args.get("theme")

    if difficulty not in DIFFICULTY_RANGES:
        return jsonify(error="invalid difficulty"), 400
    low, high = DIFFICULTY_RANGES[difficulty]

    selected_puzzles = puzzles[
        puzzles["Rating"].between(low, high)
        & (puzzles["RatingDeviation"] <= MAX_DEVIATION)
    ]

    if theme:
        selected_puzzles = selected_puzzles[
            selected_puzzles["Themes"].apply(lambda themes: theme in themes)
        ]

    if selected_puzzles.empty:
        return jsonify(error="no puzzles found"), 404

    return jsonify(selected_puzzles.sample(1).iloc[0].to_dict())
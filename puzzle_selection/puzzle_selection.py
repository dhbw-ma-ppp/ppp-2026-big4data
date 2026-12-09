from flask import Blueprint, jsonify, request
from read_data.reading_data import load_puzzle_data, DATA_FILE
from puzzle_selection.rating_to_difficulty import rating_to_difficulty, DIFFICULTIES


MAX_DEVIATION = 100

blueprint = Blueprint("puzzles", __name__)
puzzles = load_puzzle_data(DATA_FILE)
puzzle_difficulties = puzzles["Rating"].apply(rating_to_difficulty)


@blueprint.get("/puzzles/<puzzle_id>")
def get_puzzle_by_id(puzzle_id):
    row = puzzles[puzzles["PuzzleId"] == puzzle_id]
    if row.empty:
        return jsonify(error="not found"), 404
    return jsonify(row.iloc[0].to_dict())


@blueprint.get("/puzzles")
def get_puzzle_theme_difficulty():
    difficulty = request.args.get("difficulty", "easy")
    theme = request.args.get("theme")

    if difficulty not in DIFFICULTIES:
        return jsonify(error="invalid difficulty"), 400

    selected_puzzles = puzzles[
        (puzzle_difficulties == difficulty) & (puzzles["RatingDeviation"] <= MAX_DEVIATION)
    ]

    if theme:
        selected_puzzles = selected_puzzles[
            selected_puzzles["Themes"].apply(lambda themes: theme in themes)
        ]

    if selected_puzzles.empty:
        return jsonify(error="no puzzles found"), 404

    return jsonify(selected_puzzles.sample(1).iloc[0].to_dict())

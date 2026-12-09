from sklearn.model_selection import train_test_split

from prediction_model.model import predict_difficulty, train_model
from puzzle_selection.rating_to_difficulty import rating_to_difficulty
from read_data.reading_data import puzzles


def baseline(themes, number_of_moves):
    """Always returns "easy" as it is the most common difficulty.
    Through testing we found out it beats returning difficulties based on
    their share of all puzzles."""
    return "easy"


def compare_to_baseline(ml_model, base_line, puzzles):
    """Returns the accuracy (share of correct predictions) of the model
    and of the baseline on the given puzzles."""
    model_correct = 0
    baseline_correct = 0

    for _, puzzle in puzzles.iterrows():
        true_difficulty = rating_to_difficulty(puzzle["Rating"])
        number_of_moves = len(puzzle["Moves"])

        if ml_model(puzzle["Themes"], number_of_moves) == true_difficulty:
            model_correct += 1
        if base_line(puzzle["Themes"], number_of_moves) == true_difficulty:
            baseline_correct += 1

    model_accuracy = model_correct / len(puzzles)
    baseline_accuracy = baseline_correct / len(puzzles)
    return model_accuracy, baseline_accuracy


train_puzzles, test_puzzles = train_test_split(puzzles, test_size=0.2, random_state=1)
test_model = train_model(train_puzzles)


def predict_with_test_model(themes, number_of_moves):
    """Predicts the difficulty with the model that never saw the test data."""
    return predict_difficulty(themes, number_of_moves, test_model)


if __name__ == "__main__":
    model_accuracy, baseline_accuracy = compare_to_baseline(
        predict_with_test_model, baseline, test_puzzles
    )
    print(f"Model accuracy:    {model_accuracy:.1%}")
    print(f"Baseline accuracy: {baseline_accuracy:.1%}")

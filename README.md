# Big4Data: Puzzle Chess

## What it does

Puzzle Chess is an application that provides chess puzzles based on the player's chosen theme and difficulty.

The project loads the Lichess puzzle dataset and uses its puzzle ratings, themes, popularity and play counts for filtering and analysis.

Features include:

- selecting puzzles by theme and or difficulty
- Selecting a difficulty level based on puzzle rating
- Tracking the player's moves and solving progress
- Displaying puzzle statistics and theme rankings
- Visualizing puzzle popularity and difficulty
- ML Model predict

## How to start it

```
uv sync
uv run python read_data/reading_data.py
uv run python statistic_page/puzzle_statistics.py
uv run main.py
```

Run the tests with `uv run pytest`.

## The data

The project uses chess puzzle data from [database.lichess.org](https://database.lichess.org),
licensed under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

The data includes:

- Puzzle IDs
- FEN positions
- Moves
- Puzzle ratings
- Rating deviations
- Popularity scores
- Number of plays
- Chess themes
- Opening tags

The project currently uses only the columns required for loading, filtering and statistical analysis.

### What the data reflects, and what it doesn't

The dataset contains puzzles created from Lichess games and classified by difficulty, theme and popularity.

It can be used to:

- Identify themes that occur at different difficulty levels
- Compare puzzle popularity across rating ranges
- Rank themes by average puzzle rating
- Select puzzles based on theme and difficulty

Limitations

- The dataset does not represent every chess position or player.
- The ratings reflect Lichess's puzzle-solving population.
- Popularity and play counts may be influenced by when a puzzle was published.
- The data is biased toward positions and themes preferred or encountered by Lichess users.
- The dataset cannot guarantee that a puzzle has the optimal difficulty for every player.
- A large proportion of puzzles may share only a small number of themes.
- The project does not yet provide a complete representation of a chess game or user performance.

## Model and Baseline

The project uses a `DecisionTreeClassifier` to predict whether a chess puzzle is easy,
medium or hard.

### Features

- Puzzle themes
- Number of moves

### Target Classes

- `easy`: rating below 1200
- `medium`: rating from 1200 to 1799
- `hard`: rating of 1800 or higher

The model uses a decision tree with a maximum depth of 3 and a fixed random state.
It is trained on a sample of 50,000 puzzles.

### Baseline

The baseline achieved an accuracy of **30%**. It selected the difficulty level based on
the distribution of difficulty ratings in the Lichess puzzle data.

### Model

The model uses puzzle themes and the number of moves as features. The best model
achieved an accuracy of **58%**, compared to 30% for the baseline.

## Team

| Member  | GitHub         | Main work packages                 |
| ------- | -------------- | ---------------------------------- |
| Oskar   | Oska-r         | prediction model, puzzle selection |
| Vincent | VincentMoegele | Statistic page, README             |
| Jay     | jay-temme      | Frontend                           |
| Mark    | Mark230307     | Statistic page                     |

The work packages are on the Project board of this repository. How we work: see
[WORKFLOW.md](WORKFLOW.md).

import pandas as pd
import pytest
from statistic_page.puzzle_statistics import print_report, summarize


def sample_puzzles():
    """Two easy fork puzzles and one hard pin puzzle."""
    return pd.DataFrame(
        {
            "Rating": [900, 1100, 2000],
            "RatingDeviation": [50, 50, 50],
            "Popularity": [60, 80, 90],
            "Themes": ["fork", "fork", "pin"],
        }
    )


def popularity_puzzles():
    """Easy mixes valid and invalid scores, medium uses the limits, hard has no valid score."""
    return pd.DataFrame(
        {
            "Rating": [1000] * 5 + [1500] * 2 + [2000],
            "RatingDeviation": [50] * 8,
            "Popularity": [60, 80, None, 101, -101, -100, 100, 101],
            "Themes": ["fork"] * 8,
        }
    )


def test_themes_per_rating_range():
    _, _, _, theme_counts, _ = summarize(sample_puzzles())

    assert theme_counts["fork"] == {"easy": 2}
    assert theme_counts["pin"] == {"hard": 1}


def test_popularity_by_rating_range(capsys):
    print_report(sample_puzzles())

    # Read the printed report and simplify the spacing.
    output = " ".join(capsys.readouterr().out.split())

    # The easy puzzles average (60 + 80) / 2 = 70.
    assert "easy (0–1199): 70.0" in output
    assert "hard (1800–4000): 90.0" in output


def test_hardest_theme(capsys):
    print_report(sample_puzzles())
    output = capsys.readouterr().out

    # Read the first row underneath the ranking heading.
    ranking = output.split("HARDEST THEMES BY AVERAGE PUZZLE RATING\n")[1]
    first_row = ranking.splitlines()[0].split()

    # Pin averages 2000. Fork averages (900 + 1100) / 2 = 1000.
    assert first_row[0] == "pin"
    assert float(first_row[1]) == 2000


def test_rating_band_boundaries_at_maximum_deviation():
    # Both endpoints of every band are included, and a deviation of exactly 100 is selectable.
    puzzles = pd.DataFrame(
        {
            "Rating": [0, 1199, 1200, 1799, 1800, 4000],
            "RatingDeviation": [100] * 6,
            "Popularity": [10, 20, 30, 40, 50, 60],
            "Themes": ["fork"] * 6,
        }
    )

    bands, popularity, scored, counts, rating_sums = summarize(puzzles)

    assert bands == {"easy": 2, "medium": 2, "hard": 2}
    assert popularity == {"easy": 30, "medium": 70, "hard": 110}
    assert scored == {"easy": 2, "medium": 2, "hard": 2}
    assert counts == {"fork": {"easy": 2, "medium": 2, "hard": 2}}
    assert rating_sums == {"fork": 0 + 1199 + 1200 + 1799 + 1800 + 4000}


@pytest.mark.parametrize(
    ("rating", "deviation"),
    [
        (-1, 50),
        (4001, 50),
        (1000, 101),
        (None, 50),
        ("unknown", 50),
        (1000, None),
        (1000, "unknown"),
    ],
)
def test_ineligible_row_does_not_contribute(rating, deviation):
    puzzles = pd.DataFrame(
        {
            "Rating": [1000, rating],
            "RatingDeviation": [50, deviation],
            "Popularity": [10, 90],
            "Themes": ["kept", "dropped"],
        }
    )

    bands, popularity, scored, counts, rating_sums = summarize(puzzles)

    assert bands == {"easy": 1, "medium": 0, "hard": 0}
    assert popularity == {"easy": 10, "medium": 0, "hard": 0}
    assert scored == {"easy": 1, "medium": 0, "hard": 0}
    # The hardest-theme ranking is built from these two aggregates only.
    assert counts == {"kept": {"easy": 1}}
    assert rating_sums == {"kept": 1000}


def test_invalid_popularity_is_excluded_only_from_scores():
    bands, popularity, scored, counts, _ = summarize(popularity_puzzles())

    assert bands == {"easy": 5, "medium": 2, "hard": 1}
    assert scored == {"easy": 2, "medium": 2, "hard": 0}
    assert popularity == {"easy": 140, "medium": 0, "hard": 0}
    assert counts == {"fork": {"easy": 5, "medium": 2, "hard": 1}}


def test_invalid_popularity():
    puzzles = pd.DataFrame(
        {
            "Rating": [900, 1000, 1100],
            "RatingDeviation": [50, 50, 50],
            "Popularity": [80, 150, None],
            "Themes": ["fork", "fork", "fork"],
        }
    )
    bands, popularity, scored, _, _ = summarize(puzzles)
    assert bands["easy"] == 3
    assert scored["easy"] == 1
    assert popularity["easy"] == 80

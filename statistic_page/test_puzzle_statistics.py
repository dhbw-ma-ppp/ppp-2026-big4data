import pandas as pd

from statistic_page.puzzle_statistics import print_report, summarize


def sample_puzzles():
    """Two easy fork puzzles and one hard pin puzzle."""
    return pd.DataFrame({
        "Rating": [900, 1100, 2000],
        "RatingDeviation": [50, 50, 50],
        "Popularity": [60, 80, 90],
        "Themes": ["fork", "fork", "pin"],
    })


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
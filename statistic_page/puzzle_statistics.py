from collections import Counter, defaultdict
from puzzle_selection.puzzle_selection import MAX_DEVIATION
import pandas as pd

DIFFICULTY_RANGES = {"easy": (0, 1199), "medium": (1200, 1799), "hard": (1800, 4000)}


def summarize(puzzles):
    """Count eligible puzzles once and each distinct theme once per puzzle."""
    bands = Counter()
    popularity = Counter()
    scored = Counter()
    counts = defaultdict(Counter)
    rating_sums = Counter()
    # Limit temporary DataFrames to one chunk even for a multi-million-row file.
    for start in range(0, len(puzzles), 50000):
        chunk = puzzles.iloc[start : start + 50000]
        ratings = pd.to_numeric(chunk["Rating"], errors="coerce")
        deviations = pd.to_numeric(chunk["RatingDeviation"], errors="coerce")
        scores = pd.to_numeric(chunk["Popularity"], errors="coerce")
        eligible = deviations.le(MAX_DEVIATION)
        for name, (low, high) in DIFFICULTY_RANGES.items():
            mask = eligible & ratings.between(low, high)
            selected_ratings = ratings[mask]
            bands[name] += len(selected_ratings)
            valid_scores = scores[mask & scores.between(-100, 100)]
            popularity[name] += valid_scores.sum()
            scored[name] += len(valid_scores)
            for rating, tags in zip(selected_ratings, chunk.loc[mask, "Themes"]):
                if isinstance(tags, str):
                    tags = tags.split()
                if isinstance(tags, (list, tuple, set, frozenset)):
                    for tag in set(tags):
                        if isinstance(tag, str) and tag:
                            counts[tag][name] += 1
                            rating_sums[tag] += rating
    return bands, popularity, scored, counts, rating_sums


def print_report(puzzles):
    required = {"Rating", "RatingDeviation", "Themes", "Popularity"}
    missing = required.difference(puzzles.columns)
    if missing:
        raise ValueError("Missing columns in loaded puzzle data: " + ", ".join(sorted(missing)))

    bands, popularity, scored, counts, rating_sums = summarize(puzzles)
    print(f"Selectable puzzles: {sum(bands.values()):,} (rating deviation <= {MAX_DEVIATION})")
    print("\nTHEMES PER RATING RANGE")
    print("Each column counts puzzles carrying that theme.")
    columns = list(DIFFICULTY_RANGES)
    rows = [[tag, *(counts[tag][name] for name in columns)] for tag in sorted(counts)]
    if rows:
        print(pd.DataFrame(rows, columns=["Theme", *columns]).to_string(index=False))
    else:
        print("No themes found.")

    print("\nAVERAGE POPULARITY BY RATING RANGE")
    for name, (low, high) in DIFFICULTY_RANGES.items():
        n = scored[name]
        mean = f"{popularity[name] / n:.1f}" if n else "n/a"
        print(f"{name:6} ({low}–{high}): {mean}  ({n:,} scored / {bands[name]:,} puzzles)")

    print("\nHARDEST THEMES BY AVERAGE PUZZLE RATING")
    ranking = []
    for theme, by_range in counts.items():
        total = sum(by_range.values())
        ranking.append((theme, rating_sums[theme] / total, total))
    for theme, average, total in sorted(ranking, key=lambda row: (-row[1], row[0])):
        print(f"{theme:25} {average:7.1f}  ({total:,} puzzles)")
    if not ranking:
        print("No themes to rank.")


if __name__ == "__main__":
    from read_data.reading_data import DATA_FILE, load_puzzle_data

    print_report(load_puzzle_data(DATA_FILE))

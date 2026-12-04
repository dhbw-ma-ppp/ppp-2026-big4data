def sample_puzzles(puzzles, n=500_000, seed=0):
    if n >= len(puzzles):
        return puzzles
    return puzzles.sample(n=n, random_state=seed)

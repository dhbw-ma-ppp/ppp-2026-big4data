from read_data.reading_data import load_puzzle_data, COLUMNS, DATA_FILE


def test_load_columns():
    puzzle_data = load_puzzle_data(DATA_FILE)
    assert list(puzzle_data.columns) == list(COLUMNS)

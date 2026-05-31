import argparse
from argparse import Namespace
from pathlib import Path


def parse_level(level_name: str) -> dict:
    """Return a dictionary mapping keys to their coordinates.

    Args:
        level_name (str): Level file name to parse.

    Returns:
        dict: Keys with coordinates as values for respective characters.

    Raises:
        FileNotFoundError: If level file is not found.

    """
    base_dir = Path(__file__).resolve().parent
    levels_dir = base_dir / "levels"
    full_path = levels_dir / level_name

    if not full_path.exists():
        raise FileNotFoundError(f"Level '{level_name}' not found at {full_path}")

    level_data = {}
    with full_path.open() as f:
        for i, line in enumerate(f.readlines()):

            if i == 0:  # takes the row and col at the beginning of the file as ints
                row, col = map(int, line.split())
                level_data['rows'] = row
                level_data['cols'] = col
            else:
                for j, cell in enumerate(line.strip()):
                    # goes through individual cells and adds the coordinate to its corresponding tile
                    if cell not in level_data:
                        level_data.setdefault(cell, set()).add((i - 1, j))
                    else:
                        level_data[cell].add((i - 1, j))

    return level_data


def write_output(file_name: str, ascii_grid: list, rows: int, columns: int, *, game_win: bool) -> None:
    """Write the final state of the game grid and win status to an output file.

    The first line indicates 'CLEAR' or 'NO CLEAR' based on the game_win status.
    The second line contains the dimensions (rows and columns).
    The subsequent lines contain the contents of the ASCII grid.

    Args:
        file_name (str): The name of the file to write the output to.
        ascii_grid (list): A 2D list of strings representing the game board in ASCII characters.
        game_win (bool): True if the game level was cleared (won), False otherwise.
        rows (int): The number of rows in the ascii_grid.
        columns (int): The number of columns in the ascii_grid.

    """
    if file_name is None:
        return

    base_dir = Path(__file__).resolve().parent
    full_path = base_dir / file_name

    with open(full_path, 'w') as f:
        if game_win:  # executes if level is cleared
            f.write('CLEAR' + '\n')
        else:  # executes if level is NOT cleared
            f.write('NO CLEAR' + '\n')

        f.write(f'{rows} {columns}' + '\n')
        f.writelines(''.join(row) + '\n' for row in ascii_grid)


def parse_args() -> Namespace:  # parses the terminal arguments and gives values to be defined depending on the prefix
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file")
    parser.add_argument("-m", "--moves")
    parser.add_argument("-o", "--output")
    return parser.parse_args()

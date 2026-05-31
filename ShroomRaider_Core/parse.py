import argparse
import os
import pathlib


def parse_level(level_name: str) -> dict:
    """This function takes the filename of the target level file, and outputs a dictionary which contains the row and col count as keys, with integers as values, and the corresponding tiles with their values being their coordinates.

    Args:
        filename (str): This function takes the file name as a string.

    Returns:
        dict: Returns dictionary formatted as {row: int, col: int, tiles: coords}

    """
    base = os.path.dirname(os.path.abspath(__file__))
    levels_dir = os.path.join(base, "levels")
    full_path = os.path.join(levels_dir, f"{level_name}")  # removed .txt here (it is necessary to add .txt in the initial arguments upon opening)

    if not pathlib.Path(full_path).exists():
        raise FileNotFoundError(f"Level '{level_name}' not found at {full_path}")

    level_data = {}
    with open(full_path) as f:
        for i, line in enumerate(f.readlines()):

            if i == 0:  # takes the row and col at the beginning of the file as ints
                row, col = map(int, line.split())
                level_data['rows'] = row
                level_data['cols'] = col
            else:
                for j, cell in enumerate(line.strip()):  # goes through individual cells and adds the coordinate to its corresponding tile
                    if cell not in level_data:
                        level_data.setdefault(cell, set()).add((i - 1, j))
                    else:
                        level_data[cell].add((i - 1, j))

    return level_data


def write_output(file_name: str, ascii_grid: list, game_win: bool, rows: int, columns: int) -> None:
    """This function takes the filename of the target level file, and rewrites the target file with the final board state.

    Args:
        file_name (str): This function takes the file name as a string.
        ascii_grid (list): This function takes the current board state as a list.
        game_win (bool): This function takes the boolean state of the win.


    Returns:
        None

    """
    if file_name == None:
        return

    if game_win: #executes if level is cleared
        base = os.path.dirname(os.path.abspath(__file__))
        full_path = os.path.join(base, f"{file_name}")

        with open(full_path, 'w') as f:
            f.write('CLEAR' + '\n')
            f.write(f'{rows} {columns}' + '\n')
            f.writelines(''.join(row) + '\n' for row in ascii_grid)
    else: #executes if level is NOT cleared
        base = os.path.dirname(os.path.abspath(__file__))
        full_path = os.path.join(base, f"{file_name}")

        with open(full_path, 'w') as f:
            f.write('NO CLEAR' + '\n')
            f.write(f'{rows} {columns}' + '\n')
            f.writelines(''.join(row) + '\n' for row in ascii_grid)


def parse_args(): #parses the terminal arguments and gives values to be interpretted depending on the prefix
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file")
    parser.add_argument("-m", "--moves")
    parser.add_argument("-o", "--output")
    return parser.parse_args()

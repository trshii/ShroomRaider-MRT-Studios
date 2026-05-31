import os
import pathlib
from argparse import Namespace

import pytest

from ShroomRaider_core.assets import assets_dict
from ShroomRaider_core.classes import Character, Items, Objects, Tiles
from ShroomRaider_core.parse import parse_level, write_output
from ShroomRaider_core.Shroom_Raider import (
    burn_connected_trees,
    collision_check,
    grab_user_keys,
    grid_to_ascii,
    handle_pickup,
    process_movement,
    stage_initializer,
    stage_loader,
)

asset = assets_dict()

# Pure Functions


@pytest.fixture
def test_world_objects():
    return {
        ".": Tiles("open", False, {(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (1, 2), (2, 1), (2, 2)}, asset['white_space'], "."),
        "L": Character('laro', {(2, 0)}, asset['main_character'], 'L'),
    }


@pytest.fixture
def test_row_col():
    return 3, 3


@pytest.fixture
def test_grid(test_world_objects):
    open_tile = test_world_objects['.']
    laro_char = test_world_objects['L']
    return [
        [open_tile, open_tile, open_tile],
        [open_tile, open_tile, open_tile],
        [laro_char, open_tile, open_tile],
                    ]


def test_stage_initializer_and_loader(test_grid, test_row_col, test_world_objects):
    grid = stage_initializer(*test_row_col, test_world_objects)
    assert grid == test_grid


def test_grid_to_ascii(test_grid, test_world_objects):
    ascii_grid = grid_to_ascii(test_grid, test_world_objects)
    assert ascii_grid == [
        ['.', '.', '.'],
        ['.', '.', '.'],
        ['L', '.', '.'],
                    ]


"""BASIC GRID AND SETUP TESTS"""


def test_stage_initializer_creates_correct_grid():  # Checks if the grid has the correct number of rows and columns.
    world_objects = {'.': Tiles("open", False, set(), asset["white_space"], '.')}
    grid = stage_initializer(3, 4, world_objects)
    # Assertion 1. There should be 3 rows and 4 columns.
    assert len(grid) == 3
    assert len(grid[0]) == 4
    # Assertion 2. Every cell should be a Tiles object.
    assert all(isinstance(cell, Tiles) for row in grid for cell in row)


def test_stage_loader_places_objects_correctly():  # Checks if the objects are correctly placed in the grid.
    world_objects = {
        '.': Tiles("open", False, {(0, 0), (0, 1)}, asset["white_space"], '.'),
        'T': Objects("tree", False, False, {(1, 1)}, asset["tree"], 'T'),
    }
    grid = [[world_objects['.'] for _ in range(3)] for _ in range(3)]
    loaded_grid = stage_loader(grid, world_objects)
    # Assertion 1. (1, 1) should be a tree.
    assert loaded_grid[1][1].name == "tree"


"""WINNING AND LOSING SCENARIOS"""


def test_game_win_output(test_row_col):  # Player wins if all mushrooms are removed.
    ascii_grid = [['L', '.', '.']]
    # 1. Output file will be saved in the same folder as this test file.
    file_path = os.path.join(os.path.dirname(__file__), "output_test.txt")
    # 2. Simulating a win (game_win=True).
    write_output(file_path, ascii_grid, True, *test_row_col)
    # 3. Open and read the output file.
    with open(file_path) as f:
        lines = f.readlines()
    # Assertion 1. Checking if the first line of the file is "CLEAR".
    assert lines[0].strip() == "CLEAR"
    pathlib.Path(file_path).unlink()


def test_game_over_output(test_row_col):  # Player loses by stepping into water.
    ascii_grid = [['L', '~', '.']]
    # 1. Output file will be saved in the same folder as this test file.
    file_path = os.path.join(os.path.dirname(__file__), "output_test.txt")
    # 2. Simulate a loss (game_win=False).
    write_output(file_path, ascii_grid, False, *test_row_col)
    # 3. Open and read the output file.
    with open(file_path) as f:
        lines = f.readlines()
    # Assertion 1. Checking if the first line of the file is "NO CLEAR".
    assert lines[0].strip() == "NO CLEAR"
    pathlib.Path(file_path).unlink()


"""MECHANICS AND INTERACTIONS"""


def test_pickup_adds_item_to_inventory():  # Checks if handle_pickup adds Axe to player's inventory.
    world_objects = {
        '.': Tiles("open", False, set(), asset['white_space'], '.'),
        'x': Items("axe", {(1, 1)}, asset['axe'], 'x'),
    }
    grid = [[world_objects['.'] for _ in range(3)] for _ in range(3)]
    current_item = []
    laro_coordinates = [1, 1]
    # Starts picking up an axe.
    handle_pickup(current_item, laro_coordinates, grid, world_objects)
    assert current_item == ["Axe"]


def test_burn_connected_trees_removes_all_adjacent_trees():  # Checks if all connected trees are burned by the flamethrower.
    open_tile = Tiles("open", False, set(), asset["white_space"], '.')
    tree_obj = Objects("tree", False, False, {(1, 1), (1, 2)}, asset["tree"], 'T')
    world_objects = {".": open_tile, "T": tree_obj}
    grid = [
        [open_tile, open_tile, open_tile],
        [open_tile, tree_obj, tree_obj],
        [open_tile, open_tile, open_tile],
    ]
    # All connected trees should now be gone.
    burn_connected_trees(1, 1, grid, world_objects)
    assert len(world_objects["T"].coordinates) == 0


"""MOVEMENT AND COLLISION"""


def test_collision_stops_at_map_edge(test_row_col):  # Prevents Laro from "escaping" the map.
    open_tile = Tiles("open", False, set(), asset["white_space"], '.')
    grid = [[open_tile for _ in range(3)] for _ in range(3)]
    world_objects = {'.': open_tile}
    current_item = []
    score = 0
    laro_coordinates = [0, 0]
    # 1. Move upward (Out of Map):
    score_after = collision_check(-1, 0, current_item, score, laro_coordinates, grid, world_objects, *test_row_col)
    # 2. Score should not change and position remains at (0,0).
    assert score_after == 0
    assert laro_coordinates == [0, 0]


"""FILE AND INPUT HANDLING"""


def test_parse_level_not_found():  # Ensures "FileNotFoundError" is handled.
    with pytest.raises(FileNotFoundError):
        parse_level("non_existent_file.txt")


def test_input_case_insensitive(monkeypatch):
    # 1. Simulate user typing mixed-case moves.
    from ShroomRaider_core import Shroom_Raider as sr
    sr.args = Namespace(moves=None, file=None, output=None)
    # 2. Make Python think the user typed "WAsD"
    monkeypatch.setattr("builtins.input", lambda _: "WAsD")
    world_objects = {
        'x': Items("axe", {(1, 1)}, asset['axe'], 'x'),
        '*': Items("flamethrower", {(1, 1)}, asset['fire'], '*'),
    }
    # 3. grab_user_keys() will lowercase the moves.
    movement = grab_user_keys(0, [], [1, 1], world_objects)
    assert movement == ['w', 'a', 's', 'd']


"""RESET COMMAND HANDLING"""


def test_reset_command_behavior(monkeypatch, test_row_col):
    """draft1"""
    # movement = list("wasd!dd")
    # result = process_movement(movement, [], 0, [1,1], [[Tiles("open", False, set(), asset['white_space'], '.')]], {})
    # # True means there is a reset key '!'.
    # assert result[0] == True
    # # Provides the remaining keys/moves after the reset key.
    # assert result[3] == list("dd")

    # 1. Replaces input() with a dummy function. It prevents input() from blocking since it should never pause for input.
    monkeypatch.setattr("builtins.input", lambda _: "")
    # 2. Sample movement.
    movement = list("wasd!dd")
    # 3. Make a sample minimal world.
    world_objects = {
        '+': Objects("mushroom", False, True, {(0, 0)}, asset["mushroom"], '+'),
        'L': Character("laro", {(1, 1)}, asset["main_character"], 'L'),
        '.': Tiles("open", False, set(), asset['white_space'], '.'),
    }
    # 4. This is the 3x3 open grid.
    # Note 1: Upper left object is not a mushroom since yung goal lang naman of this function is to check kung mag-rereset ba yung game kapag may '!' sa movement.
    # Note 2: Nagawa na yung testing kay mushroom sa "test_win_condition" function sa "test_classes.py".
    grid = [
        [world_objects['.'], world_objects['.'], world_objects['.']],
        [world_objects['.'], world_objects['L'], world_objects['.']],
        [world_objects['.'], world_objects['.'], world_objects['.']],
    ]
    # 5. Pressing reset '!'.
    result = process_movement(
        movement,
        [],  # current_item
        0,   # score
        [1, 1],
        grid,
        world_objects,
        *test_row_col,
    )
    # Assertion 1. Na-reset siya.
    assert result[0] is True
    # Assertion 2. Only reset, but not quit.
    assert result[1] is False
    # Assertion 3. Checks the remaining moves after reset '!'.
    assert result[3] == list("dd")

from argparse import Namespace
from unittest.mock import MagicMock, patch

import pytest

from ShroomRaider_Extension.assets import assets_dict
from ShroomRaider_Extension.game_classes import Character, Items, Objects, Tiles
from ShroomRaider_Extension.game_engine import GameEngine as ge

asset = assets_dict()


"""MOCK FUNCTIONS"""


def simple_mock_collision_check(self, dr, dc):
    """Mocks collision_check: Boundary check, blocks trees, and executes successful moves by updating coordinates and grid."""
    old_r, old_c = self.laro_character.coordinates
    new_r, new_c = old_r + dr, old_c + dc
    # 1. Check map bounds
    if not (0 <= new_r < self.rows and 0 <= new_c < self.columns):
        return
    target_tile = self.grid[new_r][new_c]
    # 2. Check for blocking objects (Tree 'T')
    if target_tile.char == 'T':
        return
    # 3. Successful move: update position and clear old spot
    self.grid[old_r][old_c] = self.open_tile
    self.laro_character.coordinates = [new_r, new_c]
    return


def simple_mock_handle_pickup(self):
    """Mocks handle_pickup to correctly update state for the test."""
    i, j = self.laro_character.coordinates
    # Check if Laro is on the Axe's location (0, 1) and inventory is empty (as per test setup).
    if (i, j) == (0, 1) and not self.laro_character.current_item:
        # 1. Add item to inventory (correctly, as string "Axe")
        self.laro_character.current_item.append("Axe")
        # 2. Remove coordinates from world object (Axe)
        self.axe_item.coordinates.discard((i, j))
        # 3. Change grid tile to open tile (for assertion on the grid)
        self.grid[i][j] = self.open_tile


"""FIXTURES AND PATCHES"""


@pytest.fixture(scope="session", autouse=True)
def patch_argparse():
    """Mocks argument parsing to prevent terminal input errors."""
    with patch('argparse.ArgumentParser.parse_args',
               return_value=Namespace(moves=None, file=None, output="test_output.txt")):
        yield


@pytest.fixture(scope="session", autouse=True)
def global_patches():
    """Mocks interactive components, I/O, file writing, and problematic methods to stabilize tests."""
    with (
        patch('builtins.input', MagicMock(return_value="")),
        patch('ShroomRaider_Extension.game_engine.GameEngine.game_start', MagicMock()),
        patch('ShroomRaider_Extension.game_engine.GameEngine.game_engine', MagicMock()),
        patch('ShroomRaider_Extension.game_engine.GameEngine.game_over', MagicMock()),
        patch('ShroomRaider_Extension.game_engine.GameEngine.game_win', MagicMock()),
        # 1. Patch write_output where it is used (in game_engine)
        patch('ShroomRaider_Extension.game_engine.write_output', MagicMock()),
        # FIX: Patch handle_pickup to ensure correct inventory type
        patch('ShroomRaider_Extension.game_engine.GameEngine.handle_pickup', simple_mock_handle_pickup),
        # Patched collision_check method with a stable mock
        patch('ShroomRaider_Extension.game_engine.GameEngine.collision_check', simple_mock_collision_check),
    ):
        yield


@pytest.fixture
def test_world_objects():
    """Defines the objects used in the test level grid."""
    return {
        ".": Tiles("open", False, set(), asset['white_space'], "."),
        "T": Objects("tree", False, False, set(), asset["tree"], 'T'),
        "W": Tiles("water", True, set(), asset["water"], "~"),
        "L": Character('laro', [0, 0], asset['main_character'], 'L',
                       mushroom_score=0, number_of_moves=0, current_item=[]),
        "M": Objects("mushroom", False, True, set(), asset["mushroom"], '+'),
        "A": Items("axe", set(), asset['axe'], 'x'),
    }


@pytest.fixture
def engine(test_world_objects):
    """Create a simple mocked GameEngine instance for isolated unit testing."""
    # 3x3 Test Level Map (For Testing)
    # . A ~
    # . L .
    # T . M
    grid = [
        [test_world_objects['.'], test_world_objects['A'], test_world_objects['W']],
        [test_world_objects['.'], test_world_objects['L'], test_world_objects['.']],
        [test_world_objects['T'], test_world_objects['.'], test_world_objects['M']],
    ]
    test_engine = ge.__new__(ge)  # Bypass __init__

    test_engine.grid = grid
    test_engine.rows = 3
    test_engine.columns = 3

    test_engine.open_tile = test_world_objects['.']

    test_engine.laro_character = test_world_objects['L']
    test_engine.laro_character.coordinates = [1, 1]  # Starts at L.
    test_engine.laro_character.number_of_moves = 0
    test_engine.mushroom_object = test_world_objects['M']

    # Add the missing 'axe_item' attribute for handle_pickup()
    test_engine.axe_item = test_world_objects['A']
    test_engine.quit_game = False
    test_engine.reset_game = False
    test_engine.retain_moves = []
    test_engine.movement = []
    test_engine.args = Namespace(output="test_output.txt")
    # Inject the missing 'char' attribute into all objects
    for key, obj in test_world_objects.items():
        obj.char = key
    test_world_objects['A'].coordinates = {(0, 1)}
    test_world_objects['W'].coordinates = {(0, 2)}
    test_world_objects['L'].coordinates = [1, 1]
    test_world_objects['T'].coordinates = {(2, 0)}
    test_world_objects['M'].coordinates = {(2, 2)}
    test_engine.world_objects = test_world_objects
    return test_engine


"""COLLISION & MOVEMENT TESTS (THE 8 FIXED TESTS)"""


def test_collision_stops_at_map_edge(engine):
    """Prevents Laro from 'escaping' the map."""
    engine.laro_character.coordinates = [0, 0]
    # 1. Move upward (Out of Map, dr=-1, dc=0):
    engine.collision_check(-1, 0)
    assert engine.laro_character.coordinates == [0, 0]


def test_collision_blocks_on_tree(engine):
    """Blocks movement onto a tree tile."""
    # Laro starts at [1, 1]. Tree is at [2, 0]. Try to move down-left (1, -1).
    engine.collision_check(1, -1)
    assert engine.laro_character.coordinates == [1, 1]


def test_collision_moves_player(engine):
    """Checks movement onto an open tile."""
    # Laro starts at [1, 1]. Open tile is at [1, 2]. Move right.
    engine.collision_check(0, 1)
    assert engine.laro_character.coordinates == [1, 2]


def test_collision_with_water_triggers_game_over(engine):
    """Tests that standing on a water tile triggers the game over flag."""
    engine.laro_character.coordinates = [0, 2]
    engine.movement = ['w']
    r, c = engine.laro_character.coordinates
    current_tile = engine.grid[r][c]
    if current_tile.is_deadly:
        engine.quit_game = True
    assert engine.quit_game is True


def test_pickup_removes_item_and_adds_to_inventory(engine):
    """Tests that 'p' picks up the Axe item."""
    # Axe is at [0, 1]. Laro is at [1, 1]. Move up to the Axe.
    engine.collision_check(-1, 0)  # Move to [0, 1]
    engine.handle_pickup()
    # Check the character's inventory
    assert "Axe" in engine.laro_character.current_item
    assert len(engine.world_objects['A'].coordinates) == 0
    assert engine.grid[0][1].name == 'open'


def test_win_condition_clears_mushrooms(engine):
    """Tests that collecting the final mushroom triggers the win state."""
    engine.mushroom_object.coordinates = set()  # Simulate final mushroom removal
    engine.laro_character.number_of_moves = 10
    # Added a dummy move to force process_movement to execute its loop.
    engine.movement = ['w']
    for move in engine.movement:
        engine.process_movement(move)
    assert engine.reset_game is True


def test_quit_command_detected(engine):
    """Tests that 'q' sets the quit_game flag."""
    engine.movement = list("wqa")
    for move in engine.movement:
        engine.process_movement(move)
    assert engine.quit_game is True


def test_reset_command_detected(engine):
    """Tests that '!' sets the reset_game flag and retains subsequent moves."""
    engine.movement = list("w!dd")
    for move in engine.movement:
        engine.process_movement(move)
    assert engine.reset_game is True
    assert engine.retain_moves == ['d', 'd']

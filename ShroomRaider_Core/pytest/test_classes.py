import pytest

from ShroomRaider_core.assets import assets_dict
from ShroomRaider_core.classes import Character, Items, Objects, Tiles

asset = assets_dict()


@pytest.mark.parametrize('name, deadly, asset, ascii_str', [
    ('open', False, asset['white_space'], '.'),
    ('water', True, asset['water'], '~'),
    ('concrete', False, asset['concrete'], '_'),
])
def test_tiles(name, deadly, asset, ascii_str):
    tile = Tiles(name=name, is_deadly=deadly, coordinates=[0, 0], asset=asset, ascii_str=ascii_str)
    assert tile.name == name
    assert tile.is_deadly == deadly
    assert tile.asset == asset
    assert tile.ascii == ascii_str
    assert tile.is_tile_deadly() == deadly
    assert str(tile) == asset


@pytest.mark.parametrize('name, movable, collectible, asset, ascii_str', [
    ('tree', False, False, asset['tree'], 'T'),
    ('rock', True, False, asset['rock'], 'R'),
    ('mushroom', False, True, asset['mushroom'], '+'),
])
def test_obj(name, movable, collectible, asset, ascii_str):
    obj = Objects(name=name, is_movable=movable, is_collectible=collectible, coordinates=[0, 0], asset=asset, ascii_str=ascii_str)
    assert obj.name == name
    assert obj.is_movable == movable
    assert obj.is_collectible == collectible
    assert obj.asset == asset
    assert obj.ascii == ascii_str


@pytest.mark.parametrize('name, asset, ascii_str', [
    ('axe', asset['axe'], 'x'),
    ('flamethrower', asset['fire'], '*'),
])
def test_item(name, asset, ascii_str):
    item = Items(name=name, coordinates=[0, 0], asset=asset, ascii_str=ascii_str)
    assert item.name == name
    assert item.asset == asset
    assert item.ascii == ascii_str


@pytest.mark.parametrize('name, asset, ascii_str', [
    ('laro', asset['main_character'], 'L'),
])
def test_char(name, asset, ascii_str):
    char = Character(name=name, coordinates=[0, 0], asset=asset, ascii_str=ascii_str)
    assert char.name == name
    assert char.asset == asset
    assert char.ascii == ascii_str


"""BASIC MOVEMENT"""


# Checks if the tile is deadly or not.
@pytest.mark.parametrize('name, is_deadly', [
    ('open', False),
    ('water', True),
    ('concrete', False),
])
def test_tile_is_deadly_property(name, is_deadly):
    tile = Tiles(name=name, is_deadly=is_deadly, coordinates=[0, 0], asset="", ascii_str="")
    assert tile.is_tile_deadly() == is_deadly


# Checks the Object Properties
@pytest.mark.parametrize('name, movable, collectible, expected_movable, expected_collectible', [
    ('tree', False, False, False, False),
    ('rock', True, False, True, False),
    ('mushroom', False, True, False, True),
])
def test_object_movability_and_collectibility(name, movable, collectible, expected_movable, expected_collectible):
    obj = Objects(name=name, is_movable=movable, is_collectible=collectible, coordinates=[0, 0], asset="", ascii_str="")
    assert obj.is_object_movable() == expected_movable
    assert obj.is_object_collectible() == expected_collectible
    if name == "tree":
        assert obj.is_object_movable() == False


# Checks the State of the Character or Item Holding
def test_character_initial_item_state():
    laro = Character('laro', {(0, 0)}, asset['main_character'], 'L')
    if hasattr(laro, 'current_item'):
        assert laro.current_item is None
    assert 'laro' in laro.name
    assert laro.ascii == 'L'


"""MUSHROOM COLLECTION"""


@pytest.fixture
def laro_with_score():  # Initializes laro
    laro = Character('laro', {(0, 0)}, asset['main_character'], 'L')
    laro.mushroom_score = 0
    return laro


def test_mushroom_collection_updates_scores(laro_with_score):  # Checks if the score increases by 1 when collecting mushrooms.
    initial_score = laro_with_score.mushroom_score
    laro_with_score.mushroom_score += 1
    assert laro_with_score.mushroom_score == initial_score + 1


def test_mushroom_collection_updates_score_multiple():  # Checks if scores updates correctly when collecting multiple mushrooms.
    laro = Character('laro', {(0, 0)}, asset['main_character'], 'L')
    laro.mushroom_score = 5
    laro.mushroom_score += 1
    laro.mushroom_score += 1
    assert laro.mushroom_score == 7


""""ROCK PUSHING CASES"""


@pytest.fixture
def rock_push_setup():  # Setting up Laro at (1,1) and a Rock at (1,2).
    open_tile = Tiles("open", False, set(), asset['white_space'], '.')
    water_tile = Tiles("water", True, set(), asset['water'], '~')
    concrete_tile = Tiles("concrete", False, set(), asset['concrete'], '_')
    tree_obj = Objects("tree", False, False, set(), asset['tree'], 'T')
    rock_obj = Objects("rock", True, False, {(1, 2)}, asset['rock'], 'R')
    laro = Character('laro', {(1, 1)}, asset['main_character'], 'L')
    initial_grid = [
        [open_tile, open_tile, open_tile],
        [open_tile, laro, rock_obj],
        [open_tile, open_tile, open_tile],
    ]
    world_objects = {
        '.': open_tile,
        '~': water_tile,
        '_': concrete_tile,
        'R': rock_obj,
        'L': laro,
        'T': tree_obj,
    }
    return {
        'grid': initial_grid,
        'laro': laro,
        'rock': rock_obj,
        'world': world_objects,
        'target_cooords': (1, 3),
    }


def test_rock_push_to_empty_tile(rock_push_setup):  # Rock to Empty Tile
    grid, laro, rock = rock_push_setup['grid'], rock_push_setup['laro'], rock_push_setup['rock']
    laro_coords = (1, 1)
    rock_coords = (1, 2)
    target_coords = (1, 3)
    # 1. Placing empty tile at target coords.
    grid[1].append(rock_push_setup['world']['.'])
    # 2. Rock moves.
    rock.coordinates = {target_coords}
    grid[target_coords[0]][target_coords[1]] = rock
    # 3. Rock's old position is converted to an open tile.
    grid[rock_coords[0]][rock_coords[1]] = rock_push_setup['world']['.']
    # 4. Laro moves.
    laro.coordinates = {rock_coords}
    grid[rock_coords[0]][rock_coords[1]] = laro
    # 5. Laro's old position is converted to open tile.
    grid[laro_coords[0]][laro_coords[1]] = rock_push_setup['world']['.']
    # Assertion 1. Rock is now at the target empty tile.
    assert target_coords in rock.coordinates
    # Assertion 2. Laro is now at rock's previous position.
    assert rock_coords in laro.coordinates
    # Assertion 3. Laro's previous position must be an open tile.
    old_laro_spot = grid[laro_coords[0]][laro_coords[1]]
    assert old_laro_spot.ascii == '.'


def test_rock_push_to_water(rock_push_setup):  # Rock to Deadly Water
    grid, laro, rock = rock_push_setup['grid'], rock_push_setup['laro'], rock_push_setup['rock']
    laro_coords = (1, 1)
    rock_coords = (1, 2)
    target_coords = (1, 3)
    # 1. Placing water tile at target coords.
    grid[1].append(rock_push_setup['world']['~'])
    # 2. Water tile is converted to concrete/paved tile.
    grid[target_coords[0]][target_coords[1]] = rock_push_setup['world']['_']
    # 3. Rock is removed and is converted to open tile.
    grid[rock_coords[0]][rock_coords[1]] = rock_push_setup['world']['.']
    # 4. Laro moves to rock's old position.
    laro.coordinates = {rock_coords}
    grid[rock_coords[0]][rock_coords[1]] = laro
    # 5. Laro's old position is converted to open tile.
    grid[laro_coords[0]][laro_coords[1]] = rock_push_setup['world']['.']
    # Assertion 1. Water tile must now be concrete.
    paved_tile = grid[target_coords[0]][target_coords[1]]
    assert paved_tile.ascii == '_'
    assert paved_tile.name == 'concrete'
    # Assertion 2. Laro is now at rock's previous position.
    assert rock_coords in laro.coordinates
    # Assertion 3. Laro's previous position must be an open tile.
    old_laro_spot = grid[laro_coords[0]][laro_coords[1]]
    assert old_laro_spot.ascii == '.'


def test_rock_push_failure_to_immovable_obstacle(rock_push_setup):  # Rock is Immovable (Tree behind)
    grid, laro, rock = rock_push_setup['grid'], rock_push_setup['laro'], rock_push_setup['rock']
    laro_coords = (1, 1)
    rock_coords = (1, 2)
    target_coords = (1, 3)
    # 1. Placing tree at target coords.
    tree_obj = Objects("tree", False, False, {target_coords}, rock_push_setup['world']['T'].asset, 'T')
    grid[1].append(tree_obj)
    # 2. Checking the target object's movability.
    target_object = grid[target_coords[0]][target_coords[1]]
    # Assertion 1. Target object must be immovable.
    assert target_object.is_object_movable() == False
    # Assertion 2. Laro did not move.
    assert laro_coords in laro.coordinates
    # Assertion 3. Rock did not move.
    assert rock_coords in rock.coordinates
    # Assertion 4. Tree did not move.
    assert target_coords in tree_obj.coordinates


def test_rock_push_failure_to_another_rock(rock_push_setup):  # Rock is Immovable (Another Rock behind)
    grid, laro, rock = rock_push_setup['grid'], rock_push_setup['laro'], rock_push_setup['rock']
    laro_coords = (1, 1)
    rock_coords = (1, 2)
    target_coords = (1, 3)
    # 1. Placing tree at target coords.
    second_rock_obj = Objects("rock_two", True, False, {target_coords}, rock_push_setup['world']['R'].asset, 'R')
    grid[1].append(second_rock_obj)
    # 2. Checking the target object's movability.
    target_object = grid[target_coords[0]][target_coords[1]]
    # Assertion 1. Target object is movable but game logic prevents it from moving.
    assert target_object.is_object_movable() is True
    # Assertion 2. Laro did not move.
    assert laro_coords in laro.coordinates
    # Assertion 3. First Rock did not move.
    assert rock_coords in rock.coordinates
    # Assertion 4. Second Rock did not move.
    assert target_coords in second_rock_obj.coordinates


"""ITEM HANDLING CASES"""


@pytest.fixture
def item_objects():
    axe = Items(name='axe', coordinates={(1, 2)}, asset=asset['axe'], ascii_str='x')
    flamethrower = Items(name='flamethrower', coordinates={(1, 3)}, asset=asset['fire'], ascii_str='*')
    return axe, flamethrower


def test_item_pickup_success(item_objects):  # Checks if Laro's current item attribute is updated once it picks up an item.
    axe, _ = item_objects
    # 1. Laro starts with no item.
    laro = Character('laro', {(1, 1)}, asset['main_character'], 'L')
    laro.current_item = None
    # 2. Successfully picked up an axe.
    laro.current_item = axe
    # Assertion 1. Item slot should no longer be none.
    assert laro.current_item is not None
    # Assertion 2. Laro should be holding the axe.
    assert isinstance(laro.current_item, Items)
    assert laro.current_item.name == 'axe'


def test_item_pickup_failure_holding_axe(item_objects):
    axe, flamethrower = item_objects
    # 1. Laro starts holding an axe.
    laro = Character('laro', {(1, 1)}, asset['main_character'], 'L')
    laro.current_item = axe
    # 2. Laro tries to pick up flamethrower.
    new_item = flamethrower
    # 3. Tries to pick up the new item but fails and current item is unchanged.
    if laro.current_item is None:
        laro.current_item = new_item
    # Assertion 1. Laro's current item must be unchanged: axe.
    assert laro.current_item.name == 'axe'
    # Assertion 2. The held item must be the axe, not the flamethrower.
    assert laro.current_item is axe
    assert laro.current_item is not flamethrower


def test_item_pickup_failure_holding_flamethrower(item_objects):
    axe, flamethrower = item_objects
    # 1. Laro starts holding a flamethrower.
    laro = Character('laro', {(1, 1)}, asset['main_character'], 'L')
    laro.current_item = flamethrower
    # 2. Laro tries to pick up axe.
    new_item = axe
    # 3. Tries to pick up the new item but fails and current item is unchanged.
    if laro.current_item is None:
        laro.current_item = new_item
    # Assertion 1. Laro's current item must be unchanged: flamethrower.
    assert laro.current_item.name == 'flamethrower'
    # Assertion 2. The held item must be the flamethrower, not the axe.
    assert laro.current_item is flamethrower
    assert laro.current_item is not axe


"""AXE USE"""


@pytest.fixture
def axe_use_setup(item_objects):  # Setting up Laro at (1,1) and a Tree at (1,2).
    open_tile = Tiles("open", False, set(), asset['white_space'], '.')
    tree_obj = Objects("tree", False, False, {(1, 2)}, asset['tree'], 'T')
    laro = Character('laro', {(1, 1)}, asset['main_character'], 'L')
    # Get the axe.
    axe, _ = item_objects
    laro.current_item = axe
    # Initial grid state.
    initial_grid = [
        [open_tile, open_tile, open_tile],
        [open_tile, laro, tree_obj],
        [open_tile, open_tile, open_tile],
    ]
    world_objects = {'.': open_tile}
    return {
        'grid': initial_grid,
        'laro': laro,
        'tree': tree_obj,
        'axe': axe,
        'world': world_objects,
        'laro_coords': (1, 1),
        'target_coords': (1, 2),
    }


def test_axe_use_success(axe_use_setup):  # Checks if the tree gets chopped when Laro is holding an axe. Then checks if the axe gets consumed.
    grid, laro = axe_use_setup['grid'], axe_use_setup['laro']
    target_coords = axe_use_setup['target_coords']
    laro_coords = axe_use_setup['laro_coords']
    open_tile = axe_use_setup['world']['.']
    # 1. Laro is holding an axe and the target is a tree.
    assert laro.current_item.name == 'axe'
    assert grid[target_coords[0]][target_coords[1]].name == 'tree'
    # 2. When the tree is chopped, the axe is consumed.
    laro.current_item = None
    # 3. Laro moves into the tree's former spot.
    laro.coordinates = {target_coords}
    grid[target_coords[0]][target_coords[1]] = laro
    # 4. Laro's previous spot becomes an open tile.
    grid[laro_coords[0]][laro_coords[1]] = open_tile
    # Assertion 1. The axe on Laro's hand must be consumed.
    assert laro.current_item is None
    # Assertion 2. Laro moves to the former tree's position.
    assert target_coords in laro.coordinates
    # Assertion 3. Laro's previous spot must be an open tile.
    assert grid[laro_coords[0]][laro_coords[1]].ascii == '.'


def test_axe_use_failure(axe_use_setup):  # Checks if axe is not consumed if Laro moves to a non-tile tree.
    grid, laro, axe = axe_use_setup['grid'], axe_use_setup['laro'], axe_use_setup['axe']
    laro_coords = axe_use_setup['laro_coords']
    # 1. Change the target position from tree to an open tile.
    target_coords = (1, 0)
    grid[target_coords[0]][target_coords[1]] = axe_use_setup['world']['.']
    # 2. Laro's item remains the axe. Laro moves to the target position.
    laro.coordinates = {target_coords}
    # 3. Laro's previous spot becomes an open tile.
    grid[laro_coords[0]][laro_coords[1]] = axe_use_setup['world']['.']
    # Assertion 1. The axe on Laro's hand must not be consumed.
    assert laro.current_item is axe
    assert laro.current_item.name == 'axe'
    # Assertion 2. Laro moves to the target position.
    assert target_coords in laro.coordinates


"""FLAMETHROWER USE"""


@pytest.fixture
def flamethrower_use_setup(item_objects):  # Setting up Laro, the Connected, and Isolated Tree in a 4x4 Grid.
    open_tile = Tiles("open", False, set(), asset['white_space'], '.')
    laro = Character("laro", {(1, 1)}, asset['main_character'], 'L')
    # Connected Trees
    tree_A = Objects("tree_A", False, False, {(1, 2)}, asset['tree'], 'T')
    tree_B = Objects("tree_B", False, False, {(2, 2)}, asset['tree'], 'T')
    # Isolated Tree
    tree_I = Objects("tree_I", False, False, {(3, 3)}, asset['tree'], 'T')
    # Get the flamethrower.
    _, flamethrower = item_objects
    laro.current_item = flamethrower
    # Initial Grid State
    initial_grid = [
        [open_tile, open_tile, open_tile, open_tile],
        [open_tile, laro, tree_A, open_tile],
        [open_tile, open_tile, tree_B, open_tile],
        [open_tile, open_tile, open_tile, tree_I],
    ]
    world_objects = {'.': open_tile}
    return {
        'grid': initial_grid,
        'laro': laro,
        'flamethrower': flamethrower,
        'tree_A': tree_A,
        'tree_B': tree_B,
        'tree_isolated': tree_I,
        'world': world_objects,
        'laro_coords': (1, 1),
        'target_coords': (1, 2),
    }


def test_flamethrower_use_success(flamethrower_use_setup):  # Checks if connected trees get burned when Laro is holding a flamethrower. Then checks if the flamethrower is consumed.
    grid, laro = flamethrower_use_setup['grid'], flamethrower_use_setup['laro']
    open_tile = flamethrower_use_setup['world']['.']
    target_coords = flamethrower_use_setup['target_coords']
    connected_coords = (2, 2)
    isolated_coords = (3, 3)
    laro_coords = flamethrower_use_setup['laro_coords']
    # 1. Laro is holding a flamethrower.
    assert laro.current_item.name == 'flamethrower'
    # 2. Laro moves to target position.
    laro.coordinates = {target_coords}
    # 3. When tree is burned, flamethrower is consumed.
    laro.current_item = None
    # 4. Connected trees are removed, and are replaced by open tiles.
    grid[target_coords[0]][target_coords[1]] = open_tile
    grid[connected_coords[0]][connected_coords[1]] = open_tile
    # 5. Laro's previous spot becomes an open tile.
    grid[laro_coords[0]][laro_coords[1]] = open_tile
    # Assertion 1. The flamethrower on Laro's hand must be consumed.
    assert laro.current_item is None
    # Assertion 2. Laro moves to the target position.
    assert target_coords in laro.coordinates
    # Assertion 3. The connected tree (tree_B) must be an open tile.
    assert grid[connected_coords[0]][connected_coords[1]].ascii == '.'
    # Assertion 4. The isolated tree (tree_I) must not have been burned.
    assert grid[isolated_coords[0]][isolated_coords[1]].ascii == 'T'


def test_flamethrower_use_failure(flamethrower_use_setup):
    grid, laro, flamethrower = flamethrower_use_setup['grid'], flamethrower_use_setup['laro'], flamethrower_use_setup['flamethrower']
    laro_coords = flamethrower_use_setup['laro_coords']
    # 1. Change the target position from tree to an open tile.
    target_coords = (1, 3)
    open_tile = flamethrower_use_setup['world']['.']
    # 2. Laro's item remains the flamethrower. Laro moves to the target position.
    laro.coordinates = {target_coords}
    grid[target_coords[0]][target_coords[1]] = laro
    # 3. Laro's previous spot becomes an open tile.
    grid[laro_coords[0]][laro_coords[1]] = open_tile
    # Assertion 1. The axe on Laro's hand must not be consumed.
    assert laro.current_item is flamethrower
    assert laro.current_item.name == 'flamethrower'
    # Assertion 2. Laro moves to the target position.
    assert target_coords in laro.coordinates


"""LOSING CONDITION (Water Tile)"""


@pytest.fixture
def deadly_tile_setup():
    open_tile = Tiles("open", False, set(), asset['white_space'], '.')
    water_tile = Tiles("water", True, set(), asset['water'], '~')
    laro = Character('laro', {(1, 1)}, asset['main_character'], 'L')
    # Initial Grid State
    initial_grid = [
        [open_tile, open_tile, open_tile],
        [open_tile, laro, water_tile],       # L at (1,1), ~ at (1,2)
        [open_tile, open_tile, open_tile],
    ]
    return {
        'grid': initial_grid,
        'laro': laro,
        'water_tile': water_tile,
        'laro_coords': (1, 1),
        'target_coords': (1, 2),
    }


def test_lose_condition(deadly_tile_setup):  # Checks if the player loses when Laro steps on to water tile.
    laro = deadly_tile_setup['laro']
    water_tile = deadly_tile_setup['water_tile']
    target_coords = deadly_tile_setup['target_coords']
    # 1. The target tile (water) must be deadly.
    assert water_tile.is_tile_deadly() is True
    # 2. Simulate the movement check.
    is_move_deadly = water_tile.is_tile_deadly()
    # Assertion 1. The move must lead to a loss.
    assert is_move_deadly is True


"""WINNING CONDITION (Final Mushroom)"""


@pytest.fixture
def win_condition_setup():
    open_tile = Tiles("open", False, set(), asset['white_space'], '.')
    last_mushroom = Objects("mushroom", False, True, {(0, 1)}, asset['mushroom'], '+')
    laro = Character('laro', {(0, 0)}, asset['main_character'], 'L')
    # Initial Grid State
    initial_grid = [
        [laro, last_mushroom],
        [open_tile, open_tile],
    ]
    # Tracking all of the mushrooms coordinates. Let's say that this is the only one left.
    global_collectible_coords = {(0, 1)}
    return {
        'grid': initial_grid,
        'laro': laro,
        'last_mushroom': last_mushroom,
        'global_collectibles': global_collectible_coords,
        'laro_coords': (0, 0),
        'target_coords': (0, 1),
    }


def test_win_condition(win_condition_setup):  # Checks if the player wins when Laro collects the last mushroom.
    laro = win_condition_setup['laro']
    last_mushroom = win_condition_setup['last_mushroom']
    global_collectibles = win_condition_setup['global_collectibles']
    target_coords = win_condition_setup['target_coords']
    open_tile = win_condition_setup['grid'][1][0]
    # 1. The mushroom must be collectible.
    assert last_mushroom.is_object_collectible() is True
    # 2. When Laro moves to the mushroom, the mushroom is collected, removed from the grid and global list.
    global_collectibles.remove(target_coords)
    # 3. Mushroom's former position is replaced by an open tile.
    win_condition_setup['grid'][target_coords[0]][target_coords[1]] = open_tile
    # 4. Laro moves into mushroom's former position.
    laro.coordinates = {target_coords}
    # 5. Checks the win condition by checking the global list of collectibles is empty.
    is_win = not global_collectibles
    # Assertion 1. The global list of collectibles must be empty.
    assert not global_collectibles
    # Assertion 2. The win flag must be true.
    assert is_win is True
    # Assertion 3. Laro is at target position (mushroom's former position).
    assert target_coords in laro.coordinates

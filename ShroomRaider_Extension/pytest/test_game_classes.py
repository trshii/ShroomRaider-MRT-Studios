import pytest

# Adjusted import path
try:
    from ShroomRaider_Extension.assets import assets_dict
    from ShroomRaider_Extension.game_classes import Character, Items, Objects, Tiles
except ImportError:
    from assets import assets_dict
    from game_classes import Character, Items, Objects, Tiles

asset = assets_dict()


"""TILES DATACLASS TESTING"""


@pytest.mark.parametrize('name, deadly, asset, ascii_str, coords', [
    ('open', False, asset['white_space'], '.', set()),
    ('water', True, asset['water'], '~', set()),
    ('concrete', False, asset['concrete'], '_', set()),
])
def test_tiles(name, deadly, asset, ascii_str, coords):
    tile = Tiles(name=name, is_deadly=deadly, coordinates=coords, asset=asset, ascii_str=ascii_str)
    assert tile.name == name
    assert tile.is_deadly == deadly
    assert tile.asset == asset
    assert tile.ascii_str == ascii_str
    assert tile.coordinates == coords
    assert str(tile) == asset  # Test __str__ method


"""OBJECTS DATACLASS TESTING"""


@pytest.mark.parametrize('name, movable, collectible, asset, ascii_str, coords', [
    ('tree', False, False, asset['tree'], 'T', set()),
    ('rock', True, False, asset['rock'], 'R', set()),
    ('mushroom', False, True, asset['mushroom'], '+', set()),
])
def test_obj(name, movable, collectible, asset, ascii_str, coords):
    obj = Objects(name=name, is_movable=movable, is_collectible=collectible, coordinates=coords, asset=asset, ascii_str=ascii_str)
    assert obj.name == name
    assert obj.is_movable == movable
    assert obj.is_collectible == collectible
    assert obj.asset == asset
    assert obj.ascii_str == ascii_str
    assert obj.coordinates == coords
    assert str(obj) == asset  # Test __str__ method


"""ITEMS DATACLASS TESTING"""


@pytest.mark.parametrize('name, asset, ascii_str, coords', [
    ('axe', asset['axe'], 'x', set()),
    ('fire', asset['fire'], '*', set()),
])
def test_items(name, asset, ascii_str, coords):
    item = Items(name=name, coordinates=coords, asset=asset, ascii_str=ascii_str)
    assert item.name == name
    assert item.asset == asset
    assert item.ascii_str == ascii_str
    assert item.coordinates == coords
    assert str(item) == asset  # Test __str__ method


"""CHARACTER DATACLASS TESTING"""


@pytest.mark.parametrize('name, asset, ascii_str, coords, score, moves, item', [
    # Current_item is an Items object or None.
    ('laro', asset['main_character'], 'L', [0, 0], 0, 0, None),
])
def test_char(name, asset, ascii_str, coords, score, moves, item):
    char = Character(name=name, asset=asset, ascii_str=ascii_str, coordinates=coords,
                     mushroom_score=score, number_of_moves=moves, current_item=item)
    assert char.name == name
    assert char.asset == asset
    assert char.ascii_str == ascii_str
    assert char.coordinates == coords
    assert char.mushroom_score == score
    assert char.number_of_moves == moves
    assert char.current_item == item
    assert str(char) == asset  # Test __str__ method

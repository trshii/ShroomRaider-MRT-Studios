import pytest

from ShroomRaider_Extension.assets import assets_dict


@pytest.mark.parametrize('test_key, expected_value', [
    ("concrete", "⬜"),
    ("water", "🟦"),
    ("white_space", "　"),
    ("main_character", "🧑"),
    ("mushroom", "🍄"),
    ("rock", "⛰️ "),
    ("tree", "🌲"),
    ("axe", "🪓"),
    ("fire", "🔥"),
])
def test_assets(test_key, expected_value):
    asset = assets_dict()
    assert asset[test_key] == expected_value

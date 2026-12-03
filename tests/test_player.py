import pytest

from mnk import Player


@pytest.mark.parametrize(
    "name, expected",
    [("       Anna  ", "Anna"), ("Anna", "Anna"), ("Anna Maria", "Anna Maria")],
)
def test_valid_name_is_stored(name, expected):
    player = Player(name, 1)
    assert player.name == expected


@pytest.mark.parametrize("name", [42, True, 9.1, None])
def test_name_with_wrong_type(name):
    with pytest.raises(TypeError):
        Player(name, 1)


@pytest.mark.parametrize("name", ["      ", "", "\t\n"])
def test_blank_name_raises_value_error(name):
    with pytest.raises(ValueError):
        Player(name, 1)

import pytest

from mnk import Player


@pytest.mark.parametrize(
    "name, expected",
    [("       Anna  ", "Anna"), ("Anna", "Anna"), ("Anna Maria", "Anna Maria")],
)
def test_valid_name_stored(name, expected):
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


def test_valid_number_stored():
    player = Player("Anna", 1)
    player2 = Player("Bob", 2)
    assert player.player_number == 1
    assert player2.player_number == 2


@pytest.mark.parametrize("number", ["1", "one", None, 1.0, True, False])
def test_number_wrong_type(number):
    with pytest.raises(TypeError):
        Player("Anna", number)


@pytest.mark.parametrize("number", [0, -5, 3])
def test_number_wrong_value(number):
    with pytest.raises(ValueError):
        Player("Dean", number)

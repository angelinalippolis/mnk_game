import pytest

from mnk import Player


class PlayerTest(Player):
    def choose_move(self, board) -> tuple:
        return (0, 0)


@pytest.mark.parametrize(
    "name, expected",
    [("       Anna  ", "Anna"), ("Anna", "Anna"), ("Anna Maria", "Anna Maria")],
)
def test_valid_name_stored(name, expected):
    player = PlayerTest(name, 1)
    assert player.name == expected


@pytest.mark.parametrize("name", [42, True, 9.1, None])
def test_name_with_wrong_type(name):
    with pytest.raises(TypeError):
        PlayerTest(name, 1)


@pytest.mark.parametrize("name", ["      ", "", "\t\n"])
def test_blank_name_raises_value_error(name):
    with pytest.raises(ValueError):
        PlayerTest(name, 1)


def test_valid_number_stored():
    player = PlayerTest("Anna", 1)
    player2 = PlayerTest("Bob", 2)
    assert player.player_number == 1
    assert player2.player_number == 2


@pytest.mark.parametrize("player_number", ["1", "one", None, 1.0, True, False])
def test_number_wrong_type(player_number):
    with pytest.raises(TypeError):
        PlayerTest("Anna", player_number)


@pytest.mark.parametrize("player_number", [0, -5, 3])
def test_number_wrong_value(player_number):
    with pytest.raises(ValueError):
        PlayerTest("Dean", player_number)


def test_player_is_abstract():
    with pytest.raises(TypeError):
        Player("Anna", 1)

from mnk import Board, Game, HumanPlayer, Player, RandomPlayer, SmartPlayer


def test_all_classes():
    assert isinstance(Board, type)
    assert isinstance(Game, type)
    assert isinstance(Player, type)
    assert isinstance(HumanPlayer, type)
    assert isinstance(RandomPlayer, type)
    assert isinstance(SmartPlayer, type)


def test_player_inheritance():
    assert issubclass(HumanPlayer, Player)
    assert issubclass(RandomPlayer, Player)
    assert issubclass(SmartPlayer, Player)

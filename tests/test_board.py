import numpy as np
import pytest

from mnk import Board
from mnk.constants import PLAYER_1, PLAYER_2

# the last 3 are edge cases
VALID_MNKS = [
    (5, 5, 4),
    (8, 8, 4),
    (10, 10, 5),
    (7, 7, 4),
    (3, 5, 3),
    (5, 4, 3),
    # edge case 1: smallest possible square field. k is the same as both, the lower and upper limit of a possible value for k.
    (2, 2, 2),
    # edge case 2: one side is 1; allowed as long as the other side is larger than 1.
    (1, 2, 2),
    # edge case 3: k is the same as the upper limit of a possible value for k (max(m, n)).
    (3, 10, 10),
]

INVALID_TYPES_MNKS = [
    (True, 5, 4),
    (8, True, 4),
    (10, 10, True),
    (7, 7, 4.0),
    ("3", 5, 3),
    (5, None, 3),
]

INVALID_VALUES_MNKS = [
    (0, 2, 2),
    (3, 0, 2),
    (5, -3, 4),
    (1, 3, 4),
    (1, 1, 2),
]

PLACE_CASES = [(4, 6, 1), (1, 2, 2)]

PLACE_OUT_OF_BOUNDS = [
    (-1, 2, 1),
    (2, -1, 2),
    (5, 3, 1),
    (3, 7, 2),
]

INVALID_PLAYER_VALUES = [0, 3]

INVALID_PLAYER_TYPES = [True, "1"]

INVALID_PLACE_TYPES = [
    (True, 4),
    (3, True),
    (3.0, 6),
    (5, 2.0),
    ("2", 1),
]


@pytest.fixture
def board():
    return Board(5, 7, 4)


@pytest.fixture
def small_board():
    return Board(2, 3, 2)


# CONSTRUCTOR
@pytest.mark.parametrize("m, n, k", VALID_MNKS)
def test_board_mnk(m, n, k):
    board = Board(m, n, k)
    assert board.m == m
    assert board.n == n
    assert board.k == k


@pytest.mark.parametrize("m, n, k", VALID_MNKS)
def test_board_array(m, n, k):
    board = Board(m, n, k)
    assert isinstance(board.array, np.ndarray)
    assert board.array.shape == (m, n)
    assert np.issubdtype(board.array.dtype, np.integer)
    assert np.all(board.array == 0)


@pytest.mark.parametrize("m, n, k", INVALID_TYPES_MNKS)
def test_invalid_types_mnk(m, n, k):
    with pytest.raises(TypeError):
        Board(m, n, k)


@pytest.mark.parametrize("m, n, k", INVALID_VALUES_MNKS)
def test_invalid_values_mnk(m, n, k):
    with pytest.raises(ValueError):
        Board(m, n, k)


def test_independent_boards():
    board1 = Board(5, 5, 4)
    board2 = Board(5, 5, 4)

    board1.place(1, 3, 1)

    assert np.all(board2.array == 0)


# PLACE()
@pytest.mark.parametrize("row, col, player_number", PLACE_CASES)
def test_place(row, col, player_number, board):
    board.place(row, col, player_number)

    assert board.array[row, col] == player_number
    assert np.count_nonzero(board.array) == 1


@pytest.mark.parametrize("player_number", [PLAYER_1, PLAYER_2])
def test_cell_occupied(player_number, board):
    board.array[2, 3] = PLAYER_1
    with pytest.raises(ValueError):
        board.place(2, 3, player_number)

    assert board.array[2, 3] == PLAYER_1
    assert np.count_nonzero(board.array) == 1


@pytest.mark.parametrize("row, col, player_number", PLACE_OUT_OF_BOUNDS)
def test_out_of_bounds(row, col, player_number, board):
    with pytest.raises(ValueError):
        board.place(row, col, player_number)

    assert np.count_nonzero(board.array) == 0


def test_place_uses_validate_player_number(small_board):
    with pytest.raises(ValueError):
        small_board.place(1, 1, 3)

    assert np.count_nonzero(small_board.array) == 0

    with pytest.raises(TypeError):
        small_board.place(1, 1, True)

    assert np.count_nonzero(small_board.array) == 0


@pytest.mark.parametrize("player_number", INVALID_PLAYER_VALUES)
def test_invalid_player_values(player_number, board):
    with pytest.raises(ValueError):
        board.place(0, 0, player_number)

    assert np.count_nonzero(board.array) == 0


@pytest.mark.parametrize("player_number", INVALID_PLAYER_TYPES)
def test_invalid_player_types(player_number, board):
    with pytest.raises(TypeError):
        board.place(0, 0, player_number)

    assert np.count_nonzero(board.array) == 0


@pytest.mark.parametrize("row, col", INVALID_PLACE_TYPES)
def test_invalid_place_types(row, col, board):
    with pytest.raises(TypeError):
        board.place(row, col, PLAYER_1)

    assert np.count_nonzero(board.array) == 0


# DISPLAY()
def test_display_empty_cells(board, capsys):
    board.display()
    output = capsys.readouterr().out
    assert "." in output
    assert "X" not in output
    assert "O" not in output


def test_display_players(board, capsys):
    board.place(0, 0, PLAYER_1)
    board.place(1, 1, PLAYER_2)
    board.display()
    output = capsys.readouterr().out
    assert "X" in output
    assert "O" in output


def test_display_labels(board, capsys):
    board.display()
    output = capsys.readouterr().out

    for letter in "abcdefg":
        assert letter in output

    for number in "12345":
        assert number in output

    assert "h" not in output
    assert "6" not in output


def test_display_two_digit_rows(capsys):
    big_board = Board(10, 10, 5)
    big_board.display()
    output = capsys.readouterr().out

    assert " 1 " in output
    assert "10 " in output


def test_display_does_not_modify_board(board, capsys):
    board.place(0, 0, PLAYER_1)
    board.place(1, 1, PLAYER_2)

    before = board.array.copy()
    board.display()

    assert np.array_equal(before, board.array)


# HELPER FUNCTIONS
def test_free_cells_empty_board(small_board):
    assert small_board.free_cells() == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
    assert np.count_nonzero(small_board.array) == 0

    for cell in small_board.free_cells():
        row, col = cell
        assert type(row) is int
        assert type(col) is int


def test_free_cells_after_place(small_board):
    small_board.array[1, 1] = 1
    assert small_board.free_cells() == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 2)]
    assert np.count_nonzero(small_board.array) == 1


def test_free_cells_full_board(small_board):
    small_board.array[:] = 1
    assert small_board.free_cells() == []
    assert np.count_nonzero(small_board.array) == 6


def test_is_full_empty_board(small_board):
    assert small_board.is_full() is False


def test_is_full_after_place(small_board):
    small_board.array[0, 0] = 1
    assert small_board.is_full() is False


def test_is_full_full_board(small_board):
    small_board.array[:] = 1
    assert small_board.is_full() is True

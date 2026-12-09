import numpy as np

from .constants import COLUMN_HEADER, EMPTY_CELL, MAX_LENGTH, PLAYER_1, PLAYER_2
from .functions import require_int, validate_player_number


class Board:
    """the Board class stores the state of the game board and knows the rules according to which a move is valid"""

    def __init__(self, m: int, n: int, k: int):
        """creates an empty board with m rows and n columns
        Args:
            m (int): number of rows
            n (int): number of columns
            k (int): number of pieces in a row needed to win

        Raises:
            TypeError: if any argument is of class bool
            TypeError: if any argument is not of class int
            ValueError: if any argument is smaller than one
            ValueError: if k is bigger than the max of m and n
        """
        for value in (m, n, k):
            require_int(value)

            if value < 1:
                raise ValueError(
                    f"{value} is smaller than one therefore an invalid value"
                )

        if m > MAX_LENGTH or n > MAX_LENGTH:
            raise ValueError(f"m:{m} or n:{n} must be at most as long as {MAX_LENGTH}")

        if k > max(m, n):
            raise ValueError(f"{k} cannot be bigger than the max of {m} and {n}")

        self.m = m
        self.n = n
        self.k = k
        self.array = np.zeros((m, n), dtype=int)

    def place(self, row: int, col: int, player_number: int) -> None:
        """places a piece at the given position if the move is valid

        Args:
            row (int): zero-based row index
            col (int): zero-based column index
            player_number (int): player number either 1 or 2

        Raises:
            TypeError: if any argument is of class bool
            TypeError: if any argument is not of class int
            ValueError: if player_number is not 1 or 2
            ValueError: if row or col is outside the board or negative
            ValueError: if the selected field is already occupied
        """

        require_int(row, "row")
        require_int(col, "col")
        validate_player_number(player_number)

        if row >= self.m or row < 0:
            raise ValueError(f"{row} is either too big or too small")

        if col >= self.n or col < 0:
            raise ValueError(f"{col} is either too big or too small")

        if self.array[row, col] != EMPTY_CELL:
            raise ValueError("The selected field is already occupied")

        self.array[row, col] = player_number

    def free_cells(self) -> list[tuple[int, int]]:
        """Analyzes the board's state for free cells. Starting in the first row, going through all columns in said row and so on and so forth.

        Returns:
            list[tuple[int, int]]: Return a list of free cells, if any were found. Return empty list, if none were found.
        """
        available_cells = []
        for row in range(self.m):
            for col in range(self.n):
                if self.array[row, col] == EMPTY_CELL:
                    available_cells.append((row, col))

        return available_cells

    def is_full(self) -> bool:
        """Evaluates if the board is full and therefore has no free cells.

        Returns:
            bool: True if no cells are free, otherwise False.
        """
        return not self.free_cells()

    def display(self):
        """prints the board with column letters and row numbers to the console without modifying the board"""
        symbols = {EMPTY_CELL: ".", PLAYER_1: "X", PLAYER_2: "O"}

        print(" ", end="  ")
        for col in range(self.n):
            print(COLUMN_HEADER[col], end=" ")
        print()

        for row in range(self.m):
            print(f"{row + 1:>2}", end=" ")
            for col in range(self.n):
                value = self.array[row, col]
                print(symbols[value], end=" ")
            print()

    def winner(self):
        pass

import numpy as np


class Board:
    """the Board class stores the state of the game board and knows the rules according to which a move is valid
    """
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
            if isinstance(value, bool):
                raise TypeError("Booleans are invalid")
            if not isinstance(value, int):
                raise TypeError(f"expected int. received {type(value).__name__} instead ")
            if value < 1:
                raise ValueError(f"{value} is smaller than one therefore an invalid value")

        if m>10 or n>10: 
            raise ValueError(f"m:{m} or n:{n} must be at most 10")
                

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

        for value in (row, col, player_number):
            if isinstance(value, bool):
                raise TypeError("Booleans are invalid")
            if not isinstance(value, int):
                raise TypeError(f"expected int. received {(type(value)).__name__} instead")

        if player_number not in (1, 2):
            raise ValueError(f"{player_number} is an invalid value")

        if row >= self.m or row < 0:
            raise ValueError(f"{row} is either too big or too small")

        if col >= self.n or col < 0:
            raise ValueError(f"{col} is either too big or too small")

        if self.array[row, col] != 0:
            raise ValueError("The selected field is already occupied")

        self.array[row, col] = player_number

    def display(self):
        """prints the board with column letters and row numbers to the console without modifying the board
        """
        symbols = {0: ".", 1: "X", 2: "O"}
        letters = "ABCDEFGHIJ"

        print(" ", end="  ")
        for col in range(self.n):
            print(letters[col], end=" ")
        print()

        for row in range(self.m):
            print(f"{row + 1:>2}", end=" ")
            for col in range(self.n):
                value = self.array[row, col]
                print(symbols[value], end=" ")
            print()

    def winner(self):
        pass

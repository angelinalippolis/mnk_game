from abc import ABC, abstractmethod

from .board import Board


class Player(ABC):
    """represent a player in the game."""

    def __init__(self, name: str, player_number: int):
        self.name = self._validate_name(name)
        self.player_number = self._validate_player_number(player_number)

    @staticmethod
    def _validate_name(name: str) -> str:
        """validate name before assigning said value to object's name attribute.

        Args:
            name (str): name to be checked

        Raises:
            TypeError: if name is not of class str
            ValueError: if name is an empty string after stripping

        Returns:
            str: validated name
        """
        if not isinstance(name, str):
            raise TypeError(f"name must be of type str. received {type(name)} instead.")

        name = name.strip().title()
        if name == "":
            raise ValueError(
                "name must not be an empty string or consist of only whitespace."
            )
        return name

    @staticmethod
    def _validate_player_number(number: int) -> int:
        """validate player_number before assigning said value to object's number attribute.
        Args:
            number (int): number to be checked

        Raises:
            TypeError: if number is not of type int
            ValueError: if number is not 1 or 2

        Returns:
            int: validated number
        """
        if type(number) is not int:
            raise TypeError(
                f"number must be of type int. received {type(number)} instead."
            )
        if number in (1, 2):
            return number
        raise ValueError(f"number must be 1 or 2. received {number} instead.")

    @abstractmethod
    def choose_move(self, board: Board) -> tuple:
        """defines a method that returns a tuple (row, col) of a possible move on the board. has to be implemented and specified in each of player's subclasses.
            choose_move() never changes the board's state or places items. the method only chooses a move.

        Args:
            board (Board): choose_move chooses based on the board's dimensions.

        Returns:
            tuple: placeholder -> all subclasses have to return a tuple of row and column with zero-based coordinates.
        """

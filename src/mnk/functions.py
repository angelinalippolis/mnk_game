from .constants import PLAYER_1, PLAYER_2


def require_int(value, variable: str = "value") -> int:
    """Checks whether a value is exactly of type int.

    Args:
        value: Value to validate.
        variable (str, optional): Name of the variable used in the error message.
            Defaults to "value".

    Raises:
        TypeError: If the value is not exactly of type int.

    Returns:
        int: The validated integer.
    """
    if type(value) is int:
        return value
    raise TypeError(f"{variable} must be of type int, received {type(value).__name__}")


def validate_player_number(number: int) -> int:
    """validate player_number before assigning or using said value.
    Args:
        number (int): number to be checked

    Raises:
        TypeError: if number is not of type int
        ValueError: if number is not 1 or 2

    Returns:
        int: validated number
    """
    require_int(number, "player_number")

    if number in (PLAYER_1, PLAYER_2):
        return number
    raise ValueError(f"player_number must be 1 or 2. received {number} instead.")

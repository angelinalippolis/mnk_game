import numpy as np
import pytest

from mnk import functions

VALID_INTS = [1, 0, 7, -1, 21, -42]

INVALID_TYPES = [True, False, None, "1", 1.0, np.int64(42)]

ERROR_MSG_PARAMS = ["row", "col", "k"]

VALID_PLAYER_NUMBERS = [functions.PLAYER_1, functions.PLAYER_2]

INVALID_PLAYER_NUMBERS = [3, 0, -7]


@pytest.mark.parametrize("number", VALID_INTS)
def test_require_int_returns_val(number):
    assert functions.require_int(number) == number


@pytest.mark.parametrize("number", INVALID_TYPES)
def test_require_int_checks_type(number):
    with pytest.raises(TypeError):
        functions.require_int(number)


@pytest.mark.parametrize("variable", ERROR_MSG_PARAMS)
def test_require_int_check_error_msg(variable):
    with pytest.raises(TypeError, match=variable):
        functions.require_int(10.0, variable=variable)


@pytest.mark.parametrize("number", VALID_PLAYER_NUMBERS)
def test_player_number_returns_number(number):
    assert functions.validate_player_number(number) == number


@pytest.mark.parametrize("number", INVALID_PLAYER_NUMBERS)
def test_player_number_value_error(number):
    with pytest.raises(ValueError):
        functions.validate_player_number(number)


@pytest.mark.parametrize("number", INVALID_TYPES)
def test_player_number_type_error(number):
    with pytest.raises(TypeError):
        functions.validate_player_number(number)

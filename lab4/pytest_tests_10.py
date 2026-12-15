import pytest
from functions import divide_elements


def test_valid_list():
    assert divide_elements([1, 2, 3, 4], 2) == [0.5, 1, 1.5, 2]

def test_negative_numbers_list():
    assert divide_elements([-5, -10, -15, -20, -25], -5) == [1, 2, 3, 4, 5]
    assert divide_elements([-5, -10, -15, -20, -25], 5) == [-1, -2, -3, -4, -5]

def test_fractional_numbers_list():
    assert divide_elements([-5.5, 10.5, -15.5, 20.5, -25.5], -5) == [1.1, -2.1, 3.1, -4.1, 5.1]

def test_0_divisor():
    with pytest.raises(ValueError):
        divide_elements([-5.5, 10.5, -15.5, 20.5, -25.5], 0)
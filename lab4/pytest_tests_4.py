import pytest
from functions import is_pangram


def test_base_pangrams():
    assert is_pangram("The quick brown fox jumps over the lazy dog") is True

def test_missing_one_two_letter():
    assert is_pangram("The quick brown fox jumps over the lazy do") is False

def test_empty_string():
    assert is_pangram("") is False

def test_pangram_with_special_chars():
    assert is_pangram("The quick brown fox jumps over the lazy dog!") is True
    assert is_pangram("!.,") is False
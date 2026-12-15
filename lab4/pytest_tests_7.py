from functions import is_strong_password


def test_valid_password():
    assert is_strong_password("Aa2345678!") is True
    assert is_strong_password("4242NKbga~!") is True

def test_invalid_password():
    assert is_strong_password("12345678") is False


def test_short_password():
    assert is_strong_password("1234") is False


def test_no_uppercase():
    assert is_strong_password("abcdefg1") is False

def test_no_lowercase():
    assert is_strong_password("1234ABCD!") is False

def test_no_digit():
    assert is_strong_password("Abcdefg!") is False


def test_no_special_char():
    assert is_strong_password("abcdA1234") is False
import pytest
from functions import word_frequency


@pytest.fixture
def sample_text():
    return "Irina Nikolayevna prepodaet matan i python i terver"


@pytest.fixture
def text_with_punctuation():
    return "Hello, world! Privet privet"


def test_base(sample_text):
    freq = word_frequency(sample_text)
    assert freq["irina"] == 1
    assert freq["nikolayevna"] == 1
    assert freq["matan"] == 1
    assert freq["python"] == 1
    assert freq["i"] == 2


def test_with_puctuation(text_with_punctuation):
    freq = word_frequency(text_with_punctuation)
    assert freq["hello"] == 1
    assert freq["world"] == 1
    assert freq["privet"] == 2


def test_empty_string():
    assert word_frequency("") == {}
from functions import flatten_list


def test_valid_list():
    assert flatten_list([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_deep_nesting():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]


def test_empty_subs():
    assert flatten_list([[], [1], [], [2, 3, []], []]) == [1, 2, 3]


def test_empty_list():
    assert flatten_list([]) == []
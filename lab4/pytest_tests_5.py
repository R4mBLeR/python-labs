from functions import group_by_length


def test_base():
    words = ["a", "ss", "dd", "fff", "gg"]
    assert group_by_length(words) == {
        1: ["a"],
        2: ["ss", "dd", "gg"],
        3: ["fff"],
    }


def test_same_length_words():
    words = ["raf", "far", "afr"]
    assert group_by_length(words) == {3: ["raf", "far", "afr"]}


def test_empty_strings():
    assert group_by_length([]) == {}
    words = ["", "a", "", "mm", ""]
    assert group_by_length(words) == {
            0: ["", "", ""],
            1: ["a"],
            2: ["mm"],
        }

    
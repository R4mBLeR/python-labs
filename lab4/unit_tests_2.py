import unittest
from functions import find_common_elements


class TestFindCommonElements(unittest.TestCase):
    def test_unique_lists(self):
        self.assertEqual(find_common_elements([1,2,3],[4,5,6]), [])
        self.assertEqual(find_common_elements(['a','b','c'],[4,5,6]), [])

    def test_common_items_lists(self):
        self.assertEqual(find_common_elements([1,2,3],[2,3,4]), [2,3])
        self.assertEqual(find_common_elements(['a','b','c'],['b','a',1]), ['a','b'])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([],[]), [])
        self.assertEqual(find_common_elements(['a','b','c'],[]), [])
        self.assertEqual(find_common_elements([],['b','a',1]), [])

    def test_dublicates_lists(self):
        self.assertEqual(find_common_elements(['a','b','c'],['a','b']), ['a','b'])
        self.assertEqual(find_common_elements([1,2,3],[1,2,3]), [1,2,3])


import unittest
from functions import compress_string


class TestCompressString(unittest.TestCase):
    def test_base_work(self):
        self.assertEqual(compress_string("aaabbcc"), "3a2b2c")
        self.assertEqual(compress_string("aaaaaabbbccc"), "6a3b3c")

    def test_unique_symb(self):
        self.assertEqual(compress_string("abc"), "abc")
        self.assertEqual(compress_string("abcdee"), "abcdee")
        self.assertEqual(compress_string("abcddddd"), "1a1b1c5d")

    def test_null_str(self):
        self.assertEqual(compress_string(""), "")





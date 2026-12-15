import unittest
from functions import count_vowels


class TestCountVowels(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("смптfgp"), 0)
        self.assertEqual(count_vowels("бвгджз"), 0)
        self.assertEqual(count_vowels("dfgh"), 0)


    def test_mixed_case(self):
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertEqual(count_vowels("Seraya"), 4)
        self.assertEqual(count_vowels("IrInA"), 3)
        self.assertEqual(count_vowels("NiKolayevna"), 6)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("Hell0, RaF!"), 2)
        self.assertEqual(count_vowels("abcde123f4gde,."), 3)
        self.assertEqual(count_vowels("'/'12214124/'/'/.'.''.;."), 0)
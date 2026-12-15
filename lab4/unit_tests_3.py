import unittest
from functions import is_prime


class TestIsPrime(unittest.TestCase):
    def test_base(self):
        self.assertEqual(is_prime(2), True)
        self.assertEqual(is_prime(4), False)
        self.assertEqual(is_prime(17), True)
        self.assertEqual(is_prime(25), False)


    def test_boundary(self):
        self.assertEqual(is_prime(0), False)
        self.assertEqual(is_prime(1), False)
        self.assertEqual(is_prime(-17), False)

    def test_big_numbers(self):
        self.assertEqual(is_prime(3571), True)
        self.assertEqual(is_prime(10000), False)
        self.assertEqual(is_prime(788119), False)



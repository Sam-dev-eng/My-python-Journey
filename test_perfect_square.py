import unittest 
from perfect_Square import get_perfect_square


class TestPerfectSquare(unittest.TestCase):
    
    def test_if_the_function_exists(self):
        get_perfect_square([5,7])

    def test_if_the_function_is_accurate(self):
        result = get_perfect_square([1,3,6,9])
        self.assertEqual(result, [True,False,False,True])

    def test_if_the_function_raises_value_Error(self):
        self.assertRaises(ValueError, get_perfect_square, [""])

    def test_if_the_function_raises_ValueError(self):
        self.assertRaises(ValueError, get_perfect_square, 90)

































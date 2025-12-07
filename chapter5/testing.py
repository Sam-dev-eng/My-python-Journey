from addition import add
import unittest 

class TestMyAdditionFunction(unittest.TestCase):

    def test_If_my_funcion_exists(self):
        add(2,3)

    def test_if_my_function_can_add_two_numbers(self):
        first_number = 2
        second_number = 2
        result = add(first_number,second_number)
        self.assertEqual(4,result)

    def test_if_i_can_add_another_number(self):
        first_num = 3
        second_num = 5
        result = add(first_num,second_num)
        self.assertEqual(result,8)

    def test_if_my_function_raises_value_error(self):
        self.assertRaises(ValueError,add,"","")













































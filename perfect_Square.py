import math
def get_perfect_square(list_of_numbers):
    if type(list_of_numbers) != list:
        raise ValueError("list_of_numbers must be a list")
    if len(list_of_numbers) == 0:
        raise ValueError("list_of_numbers must not be empty")
    for numbers in list_of_numbers:
        if type(numbers) != int:
            raise ValueError("list_of_numbers must be a list")
    new_list = []
    for numbers in list_of_numbers:
         new_list.append(math.sqrt(numbers) % 1 == 0)
    return new_list

print(get_perfect_square([1,3,6,77,8,9,33,4]))

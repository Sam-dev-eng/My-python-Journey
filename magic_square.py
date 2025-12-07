



def magic_square(two_dimensional_list):
    row = []
    column = []
    for index in range(len(two_dimensional_list)):
        row_sum = 0
        column_sum = 0
        for numbers in range(len(two_dimensional_list[index])):
            row_sum += two_dimensional_list[index][numbers]
            column_sum += two_dimensional_list[numbers][index]
        row.append(row_sum)
        column.append(column_sum)
    correct = 0
    return row == column 
    


   







numbers = [
        [2,3], [4,5]
           ]
print(magic_square(numbers))















































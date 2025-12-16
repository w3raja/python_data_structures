my_numbers = [1,2,3,4,5]

squares = [i * i for i in my_numbers]
print(squares)

# list comprehesions with condition
even_nums = [e for e in my_numbers if e%2 ==0]
print(even_nums)
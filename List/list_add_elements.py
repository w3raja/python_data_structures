my_numbers = [1,2,3,4,5]
my_numbers.append(6) # add element at last
print(my_numbers)

my_numbers.insert(1,9) # add element at index 1
print(my_numbers)

another_list = ["A","B", "C", "D"] 
my_numbers.extend(another_list) # extend will not return a value. so can't create new variable
print(my_numbers)

new_list = my_numbers
print(new_list)


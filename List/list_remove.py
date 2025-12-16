my_numbers = [1,2,3,4,5,6,2,7]
my_numbers.remove(2) # removes first occurance
print(my_numbers)

last = my_numbers.pop() # remove last value from the list
print(last)
print(my_numbers) # after pop last value is removed

my_numbers.clear() # remove all the elements
print(my_numbers)
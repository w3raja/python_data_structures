my_numbers = [1,2,3,4,5,6,7,2,2,2,2,8,9]
print(my_numbers.index(8)) # get the index value of 8

print(my_numbers.count(2)) # how many times a value is repeated in the list

my_numbers.sort()
print(my_numbers)

my_numbers.sort(reverse=True) # sort() cant be stored in a variable. it don't return a value
print(my_numbers)

my_sorted = sorted(my_numbers) # sorted  returns a list and can be stored in a variable
print(my_sorted)
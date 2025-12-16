my_numbers = [1,2,3,4,5]
new = my_numbers.copy() # used copy. so both memory address are different
print(new)

print(id(my_numbers))
print(id(new))

my_another = my_numbers # not using copy. so both memory address are pointing the same
print(id(my_another)) 
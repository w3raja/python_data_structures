my_numbers = [1,2,3,4,5]
print("Sum is: ", sum(my_numbers))
print("Max is: ", max(my_numbers))
print("Min is: ", min(my_numbers))
print("Length is: ", len(my_numbers))

for i in my_numbers: # for in gives values only
    print(i)

print("for with enumerate")
for index, val in enumerate(my_numbers): # enumerate gives index and values
    print(index, val)
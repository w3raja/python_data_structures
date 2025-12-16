my_set = {1,2,3,4,5}
print(*my_set)

my_set.add(6) # can add only one value. not add(6,7,8)
print(my_set)

# add muplitiple values in set by using update()
my_set.update([7,8,9,10])
print(my_set)

my_set.remove(8)
print(my_set)

#! throws error. because value already removed. use discard()
# my_set.remove(8) 

my_set.discard(8) # don't throw error if element not found
print(my_set)

letters = {"A","B","C","D","E"}
print(letters)
#removes and returns a random element
item = letters.pop() #removes random element. because it don't have any index
print("removed an element",item)


# find an element in a set
print("A" in letters)
print("G" in letters)

letters.clear()
print("letters are cleared: ", letters)
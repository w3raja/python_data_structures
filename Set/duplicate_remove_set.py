# converting a list to set and then to list removes duplicates
my_list = [1,2,3,4,5,2,2,4,4]
unique_list = list(set(my_list))
print(unique_list) 
# o/p: [1, 2, 3, 4, 5]

# Frozen set - Immutable set
fs = frozenset([1,2,3])
# fs.add(5) #! throws error
# fs.update([5,6,7]) #! throws error
print(type(fs)) 
# o/p: <class 'frozenset'>

new_set = set([1,2,3])
new_set.add(5)
new_set.update([6,7,8])
print(new_set)
# o/p: {1, 2, 3, 5, 6, 7, 8}

# When to Use Sets?
# Remove duplicates
# Membership testing (in)- very fast
# Mathematical set operations
# Data comparison and filtering
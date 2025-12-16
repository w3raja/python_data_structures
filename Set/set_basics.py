# Creating sets using curley braces {}
# {} is the best way to create set
my_set = {1,2,3,4,5}
empty_set = {} # this creates a dictionary. so use set([]) for empty set
print(type(empty_set))
print(my_set)


# Creating sets using set([])
empty_set_1 = set([]) # correct way for crating empty set
my_set_1 = set([1,2,3,4,5])
print(type(empty_set_1))
print(my_set_1)

# Duplicates are not allowed in sets
s1 = {1,2,3,4,5,1,1,1,1,1,1} 
# duplicates ignored automatically and shows unique values only.
print("duplicates removed: ",s1) 

# sets are unordered
# sets don't have index or slicing
# sets are mutable -can add or remove elements
# sets are hashable. because they are unique in nature


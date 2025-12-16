my_tuple = (10,20,30)
my_fruits = ("Apple", "Banana", "Mango", "Orange")
my_info = ("Ilayaraja", 32, True, 5.8)
single_tuple = (5,) # comma is mandatory for single tuple otherwise its numeric or its based on its data itself
another_single = ("Raja", )

print(single_tuple)
print(type(single_tuple))

print(f"another_tuple: {another_single} and its type {type(another_single)}")
print(my_tuple)

for i in my_fruits:
    print(i)

print("Using enumerate")
for index, val in enumerate(my_fruits):
    print(index, val)

# Tuple Properties
# tuples are ordered and index-based access
# tuples are immutable
# tuples allow duplicate values
# can store mixed data types
# fater and more memory efficient than lists
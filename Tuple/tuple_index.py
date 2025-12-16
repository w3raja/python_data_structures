my_tuples = (1,2,3,4,5)

print(my_tuples[0])
print(my_tuples[-1])
print(my_tuples[0:2])

# my_tuples[1] = 30 #! throws error. tuples are immutable

my_t = my_tuples + (10,)
print(my_t)

print(my_t.index(5))
print(my_t.count(2))

# tuples have only two built-in methods
# index and count
# faster than lists
# can be dictionary keys

location = {
    (10,20) : "Chennai",
    (28, 77): "Delhi"
}

print(location)
print(type(location))
print(location[(10,20)]) # (10,20) is a tuple 

# tuple have unique keys
# data = { [1, 2]: "Chennai" } #! throw error
# list have duplicate values and not hashable. so keys are unsafe
# so lists cannot be a dictionary keys but tuples can be a dictionary keys
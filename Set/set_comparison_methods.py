# set comparision methods returns boolean 
set_a = {1,2}
set_b = {1,2,3}

# issubset()
print(set_a.issubset(set_b)) # o/p: True

a = {1,2}
b = {3,4}
print(a.issubset(b)) # o/p: Fasle

# issuperset()
print(set_b.issuperset(set_a)) # o/p: True
print(b.issuperset(a)) # o/p False

# isdisjoint()
# return true if no common elements are found
print(a.isdisjoint(b)) # o/p: True
print(set_a.isdisjoint(set_b)) # o/p: False
set_a = {1,2,3}
set_b = {3,4,5}

# union combines both the values and gives unique value
print("union:        ", set_a.union(set_b))
print("union using | ", set_a | set_b) 
# o/p: {1,2,3,4,5}

# intersection gives common values present in both
print("intersection: ", set_a.intersection(set_b))
# o/p: {3}

# difference() gives element in first set not in second
# element 3 is present in set_b so outpup is {1,2} only
print(set_a.difference(set_b)) 
# o/p: {1,2}

# symmentric_difference() or ^
# shows elements in either set, but not both
print(set_a.symmetric_difference(set_b))
# o/p: {1,2,4,5}
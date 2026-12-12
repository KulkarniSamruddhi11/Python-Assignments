#Q.2

a = 10
b = 10

print(id(a)) #140713787753880
print(id(b)) #140713787753880

# In the above case, a and b both store the same value 10 (integer). 
# Therefore, python uses the reuses the object for both a and b 
# and gives both the same memory address 
# and can be viewed using id(): (140713787753880, 140713787753880)

a=[10]
b=[10]
print(id(a)) #2899088946944
print(id(b)) #2899088830464

# In the second case, a and b also store the same value 10 
# but here they are stored in a list.
# Thus, python creates 2 different objects for a and b 
# and that's why they have different memory addresses 
# and can be viewed using id(): (2899088946944, 2899088830464)

print(getsizeof(a)) # 64
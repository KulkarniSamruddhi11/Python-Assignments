from sys import getsizeof

var = "Lotus"
print("Data inside variable var is: ", var)

#Data type:
print("Data type of var is: ", type(var))

#Memory address:
print("Memory address of var is: ", id(var))

#Size in bytes:
print(f"Size of var in bytes is: {getsizeof(var)} bytes")

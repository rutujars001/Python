import sys

user_input = input("Enter any value: ")

print("Data type: ", type(user_input))
print("Memory address: ", id(user_input))
print("Size in bytes: ", sys.getsizeof(user_input))
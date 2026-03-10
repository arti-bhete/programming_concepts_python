# Write a Python program to convert a given list of integers and a tuple of integers 
# into a list of strings. Use Python map.
# Given list and tuple
list_integers = [1, 2, 3, 4, 5]
tuple_integers = (6, 7, 8, 9, 10)

# Convert list of integers to list of strings
list_str = list(map(str, list_integers))

# Convert tuple of integers to list of strings
tuple_str = list(map(str, tuple_integers))

print("List of strings:", list_str)
print("Tuple of strings:", tuple_str)
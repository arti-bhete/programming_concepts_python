#  Write a program that reads a string from keyboard and display:
# a) The number of uppercase letters in the string
# b) The number of lowercase letters in the string
# c) The number of digits in the string
# d) The number of whitespace characters in the string
# Read input from the user
text = input("Enter a string: ")

# Count uppercase letters
uppercase_count = sum(1 for char in text if char.isupper())

# Count lowercase letters
lowercase_count = sum(1 for char in text if char.islower())

# Count digits
digit_count = sum(1 for char in text if char.isdigit())

# Count whitespace characters
whitespace_count = sum(1 for char in text if char.isspace())

# Display the results
print("Uppercase letters:", uppercase_count)
print("Lowercase letters:", lowercase_count)
print("Digits:", digit_count)
print("Whitespace characters:", whitespace_count)
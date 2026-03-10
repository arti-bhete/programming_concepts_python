# Write a program in Python to read a string from the keyboard. 
# Replace each ‘This’ word with ‘That’ word in this String.
# Example:
# Input: This is me and This is my python program.
# Output: That is me and That is my python program
# Read input from the user
text = input("Enter a string: ")

# Split the string into words
words = text.split()

# Replace 'This' with 'That' for each word
updated_words = ["That" if word == "This" else word for word in words]

# Join the words back into a string
updated_text = " ".join(updated_words)

print("Updated string:", updated_text)
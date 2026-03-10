# Count the number of spaces in a string
text="""i like python it is a interpreted language."""
spaces=text.count(' ')
print(spaces)

# using list comprehension
text = "Python is very powerful"

spaces = sum([1 for char in text if char == ' '])
print(spaces)
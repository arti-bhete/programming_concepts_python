#  Write a function in python to count the number of lines from a text file "story.txt" which is not starting
# with an alphabet "C".
# Example: If the file "story.txt" contains the following lines
# Connecting DB’s with Python.
# Working with DB’s using Python.
# Accessing and Manipulating DB’s.
# Creation of Python virtual Environment.
# Working with beautiful soup.
# Working with matplotlib, seaborn.
# The function should display the output as 4
with open("story.txt", 'w') as file:
    file.write("""Connecting DB’s with Python.
     Working with DB’s using Python.
     Accessing and Manipulating DB’s.
     Creation of Python virtual Environment.
     Working with beautiful soup.
     Working with matplotlib, seaborn.
     The function should display the output as 4""")
    
def count_lines_not_starting_with_C(filename):
    count = 0
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()  # Remove leading/trailing spaces
            if line and not line.startswith('C'):
                count += 1
    return count

# Example usage
filename = "story.txt"
result = count_lines_not_starting_with_C(filename)
print(f"Number of lines not starting with 'C': {result}")
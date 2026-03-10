text = """Python is a high-level general-purpose programming language. Its design philosophy
emphasizes code readability with the use of significant indentation. Python is dynamically typed and
garbage-collected. It supports multiple programming paradigms, including structured, object-oriented
and functional programming."""

# Convert text to lowercase
text_lower = text.lower()

# Dictionary to store counts
letter_count = {}

for char in text_lower:
    if char.isalpha():  # only letters
        if char in letter_count:
            letter_count[char] += 1
        else:
            letter_count[char] = 1

# Print the occurrences
for letter, count in sorted(letter_count.items()):
    print(f"{letter}: {count}")
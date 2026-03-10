# 1. Write a Python program that finds the longest word in a list of strings. Use map() to calculate the length
# of each word, and filter() to get the word with the maximum length.
# words = ["python", "functional", "programming", "is", "powerful"]

words = ["python", "functional", "programming", "is", "powerful"]

# Step 1: Find the maximum length
lengths = list(map(len, words))
max_length = max(lengths)

# Step 2: Filter words with the maximum length
longest_words = list(filter(lambda w: len(w) == max_length, words))

print("Longest word(s):", longest_words)
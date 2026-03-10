# Extract vowels from a string using list comprehension. 
# Input: "education"
# using for loop.
word = "education"
vowels= ['a','e','i','o','u']
for i in word:
    for j in vowels :
        if i==j : print(i)
# using list comprehension.
extracted_vowels=  [char for char in word if char in vowels]

print(extracted_vowels)
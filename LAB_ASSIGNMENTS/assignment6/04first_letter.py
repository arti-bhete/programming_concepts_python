#  Get the first letter of each word in a sentence.
# Input: "Python is very powerful"
# using list comprehension.


sentence = "Python is very powerful"

first_letters = [word[0] for word in sentence.split()]

print(first_letters)


# using lambda funtion
sentence = "Python is very powerful"

first_letters = list(map(lambda word: word[0], sentence.split()))
print(first_letters)
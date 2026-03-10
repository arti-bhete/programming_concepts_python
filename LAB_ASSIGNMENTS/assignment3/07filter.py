#Write a function filter_long_words() that takes a list of words and an integer len and
# returns the list of words that are longer than len


def filter_long_words(words, length):
    result = []
    for w in words:
        if len(w) > length:
            result.append(w)
    return result

# input
words = input("Enter words separated by space: ").split()
l = int(input("Enter length: "))

# function call
long_words = filter_long_words(words, l)

print("Words longer than", l, "are:", long_words)
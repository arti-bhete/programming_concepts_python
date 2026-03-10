#  Generate all possible pairs from two strings using list comprehension.
# Input: "ab" and "cd.
#using list comprehension output as a string 
str1='ab'
str2='cd'

pairs = [c1 + c2 for c1 in str1 for c2 in str2]
print(pairs)
# using list comprehension output as a tuple
from itertools import product

s1 = "ab"
s2 = "cd"

pairs = list(product(s1, s2))
print(pairs)
# using for loop
s1 = "ab"
s2 = "cd"

pairs = []
for c1 in s1:
    for c2 in s2:
        pairs.append((c1, c2))

print(pairs)
# Extract all odd numbers from a given list using list comprehension.
# numbers = [1, 2, 3, 4, 5, 6, 7]

numbers = [1, 2, 3, 4, 5, 6, 7]
odd_num = list(filter(lambda n: n%2 !=0,numbers))
print(odd_num)
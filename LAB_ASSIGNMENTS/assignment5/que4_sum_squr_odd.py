# Write a Python program that calculates the sum of the squares of all odd numbers in a list of integers
# using map() and filter().
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
odd_nums=list(filter(lambda n : n %2 != 0 , numbers))
print(f"odd_numbers={odd_nums}")
square=list(map(lambda n : n**2 , odd_nums))
print(f"squares={square}")
addition=sum(square)
print(f"addition=  {addition}")
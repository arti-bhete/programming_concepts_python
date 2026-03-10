# Write a Python program to calculate square of all numbers in a list using map()

def function3():
 numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 print(f"numbers = {numbers}")
 square = lambda n: n ** 2
 squares = list(map(square, numbers))
 print(f"squares = {squares}")

function3()
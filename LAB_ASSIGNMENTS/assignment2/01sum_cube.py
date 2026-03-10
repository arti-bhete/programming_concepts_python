#Program to accept 5 int value and calculate sum of cube of all numbers [Write cube function
# print("enter 5 integer values : ")
# function to calculate cube
def cube(n):
    return n ** 3

sum_cubes = 0

print("Enter 5 integer values :")

for i in range(5):
    num = int(input())
    sum_cubes += cube(num)

print("Sum of cubes =", sum_cubes)
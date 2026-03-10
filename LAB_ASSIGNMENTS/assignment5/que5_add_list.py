#  Write a Python program that adds two lists element-wise using the map() function.
# Input:
# list1 = [1, 2, 3, 4, 5]
# list2 = [5, 4, 3, 2, 1]

list1 = [1, 2, 3, 4, 5]
list2 = [5, 4, 3, 2, 1]

sum_list = list(map(lambda x, y: x + y, list1, list2))

print("Element-wise sum:", sum_list)
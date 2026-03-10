#  Write a program to find out the frequency of each number in stored in a 
# list using a python dictionary.
# List1 = [1,2,3,4,5,6,7,8,9,7,6,2,4,2,5,23,6,4]
# Output ={1: 1, 2: 3, 3: 1, 4: 3, 5: 2, 6: 3, 7: 2, 8: 1, 9: 1, 23: 1}


list1 = [1,2,3,4,5,6,7,8,9,7,6,2,4,2,5,23,6,4]
num_freq= {num: list1.count(num) for num in list1}
print(num_freq)
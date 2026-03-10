# Find and  display the largest number of a list without using built-in function max().
#  Your program should  ask the user to input values in list from keyboard
numbers = []
for _ in range(10):
    numbers.append(int(input('Enter a number: ')))
print(f"list={numbers}")
print("_"*80) 


 # sort the values in ascending order
numbers.sort()
print(f"sorted numbers = {numbers}")
print("_"*80)



len(numbers)
print(f"leng ={len(numbers)}")
index=(len(numbers)-1)
print(f"max value is = {numbers[index]}")
 
    #enter the list 
    #sort the list in ascending order 
    #find the length of list 
    #find the value in last index 
    #print that last value from the list
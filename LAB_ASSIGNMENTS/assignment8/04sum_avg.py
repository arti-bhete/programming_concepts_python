#  Write a Python program to store 5 numbers in a list and print their sum and average
# code1

my_list=[10,20,30,50]
result = sum([i for i in my_list])
average=result/5
print(f"my_list=  {my_list}")
print(f"sum=      {result}")
print(f"average = {average}")


# code2
# list by user 

n=5
my_list=[]
for i in range(n):
    value=int(input(f"enter value {i+1}:")) # to print list in iteger use int data type 
    my_list.append(value)

print(f"my_list = {my_list}")

result=sum(my_list)
print(result)

average=result/5
print(average)

# code 3 
# data =(input("enter no. with spaces:"))
# my_list= data.split() it will give list of string.and this can not be changed to integer 
# print(my_list) 
# my = int( my_list) int() argument must be a string, not 'list'


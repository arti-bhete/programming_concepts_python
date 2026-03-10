#  Write a Python program to find the maximum and minimum number in a list
numbers=[10,70,50,40,30]
a= min(numbers)
print(f"min_num= {a}")
b=max(numbers)
print(f"max_num = {b}")


#  code2 
munbers= [10,70,50,40,30]
ascending_list = sorted(numbers)

print(ascending_list)

largest_number = sorted(numbers)[-1]
print(largest_number)

smallest_num= sorted(numbers)[-5]
print(smallest_num)
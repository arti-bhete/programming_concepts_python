# Define a function subtract() that takes two lists and returns difference 
# (i.e. excess elements from list1).
# If list1 = [10, 20, 30, 40] and list2 = [30, 40, 50, 60], then result should be [10, 20]


list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
c = list(set(list1) - set(list2))
print(c)

# or 

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5]
c = [x for x in list1 if x not in list2]
print(c)
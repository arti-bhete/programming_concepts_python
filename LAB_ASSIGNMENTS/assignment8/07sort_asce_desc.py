#  Write a Python program to sort a list in ascending and descending order
numbers= [12 ,6,34,26,17,65,14,54,43,22]
print(f"numbers   =      {numbers}")

# sorted_list = sorted(numbers)
# print(f"ascending_list=  {sorted_list}")

# desc= sorted_list[::-1]
# print(f"descending_list= {desc}")

numbers.sort()
print(numbers)
#  this wil give output as none.


# code 2
def function4():
    # list of numbers
    numbers = [10, 9, 3, 6, 7, 4, 2,  8, 1]
    print(f"numbers = {numbers}")

    # sort the values in ascending order
    numbers.sort()
    print(f"numbers = {numbers}")

    # sort the values in descending order
    numbers.sort(reverse=True)
    print(f"numbers = {numbers}")

# function4()

def function5():
    # list of numbers
    numbers = [10, 9, 3, 6, 7, 4, 2,  8, 1]
    print(f"numbers = {numbers}")

    # reverse the collection
    numbers.reverse()
    print(f"numbers = {numbers}")

# function5()

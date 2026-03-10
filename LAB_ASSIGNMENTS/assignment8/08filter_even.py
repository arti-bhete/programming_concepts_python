def function1():
    # list of numbers
    numbers = [10, 13, 58, 90, 24, 27, 33, 30, 47]
    print(f"numbers      = {numbers}")

    # find only even numbers from the numbers collection
    even_numbers = []
    for number in numbers:
        # check if the number is even
        if number % 2 == 0:
            # add the number to even_numbers collection
            even_numbers.append(number)

    print(f"even numbers = {even_numbers}") 

# function1()
def function2():
    # list of numbers
    numbers = [10, 13, 58, 90, 24, 27, 33, 30, 47]
    print(f"numbers      = {numbers}")

    # write a function for selecting the number
    def is_even(number):
     return number % 2 == 0
    # is_even = lambda n: n % 2 == 0
    even_numbers = []
    for number in numbers:
        # check if the number is even
        if is_even(number):

            # add the number to even_numbers collection
            even_numbers.append(number)

    print(f"even numbers = {even_numbers}") 

# function2()

def function3():
    # list of numbers
    numbers = [10, 13, 58, 90, 24, 27, 33, 30, 47]
    print(f"numbers      = {numbers}")

    # write a function for selecting the number
    is_even = lambda n: n % 2 == 0

    # find only even numbers from the numbers collection
    even_numbers = list(filter(is_even, numbers))
    print(f"even numbers = {even_numbers}") 

function3()
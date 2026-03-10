 #accepts a list from user and print the alternate element of list
list_data = []

for _ in range(10):
    list_data.append(input('Enter a number: '))

print(f"list={list_data}")
def alternate_elements(list_data):
    # empty list 
    result = []
    for item in list_data[::2]:
        result.append(item)
    print(f"result = {result}")
alternate_elements(list_data)



#  Write a program to sum all the values of a dictionary.
# Hint:  dict1 = {‘key 1’: 200, ‘key 2’: 300} 
dict1 = {'key1': 200,' key2': 300,'key3':400,'key4':500,'key5':600} 
values= dict1.values()
print(f"dict1_values={values}")

add_values = sum(values)
print(f"sum={add_values}")
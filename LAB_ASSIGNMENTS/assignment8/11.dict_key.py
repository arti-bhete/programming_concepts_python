#  Write a Python program to check whether a key exists in a dictionary
# student_dict={"name":"arti", "age":30,"marks":66}
# print(f"keys    = {student_dict.keys()}")

# if student_dict.get('age') == None:
#      print("Not Present")
# else:
#      print("Present")



     # Example dictionary
d = {'a': 1, 'b': 2, 'c': 3}

# Key to check
key = 'b'
print(key in d)  # Output: True

key = 'g'
print(key in d)  # Output: False
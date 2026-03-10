# Write a Python program to count the frequency of characters in a string using a
# dictionary
name="python"
dict={}
for char in name:
 if char in dict:
        dict[char] += 1
 else:
      dict[char] = 1
print(dict) 


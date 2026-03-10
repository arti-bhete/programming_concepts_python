# Write a Python program that filters out all strings that have more than 5 characters 
# from a list of strings using the filter() function.
# Input: words = ['Red', 'Green', 'Yellow', 'Purple', 'Orange']

words= ['Red', 'Green', 'Yellow', 'Purple', 'Orange']
string=list(map(lambda n: len(n)>5 , words))
print(string)

words= ['Red', 'Green', 'Yellow', 'Purple', 'Orange']
string=list(filter(lambda n: len(n)>5 , words))
print(string)
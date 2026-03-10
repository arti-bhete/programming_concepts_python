# Write a function in Python to count and display the total number of words in a text file.
# Note: use above "story.txt" file
with open("story.txt" , 'r') as  file:
    data= file.read()
    print(data)
words = data.split(' ') 
# words=tuple(data)   #it gives no. of charcters
print(words)
count=len(words)
print(count)


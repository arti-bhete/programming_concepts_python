"""" Write a program to accept a 4 digit number and
#a. Display face value of each decimal digit.
#b. Display place value of each decimal digit.
#c. Display no in reverse order by changing decimal place values."""       

num = int(input("Enter a 4 digit number: "))

d1 = num // 1000
d2 = (num // 100) % 10
d3 = (num // 10) % 10
d4 = num % 10
# a. Face values
print("\nFace values:")
print(d1, d2, d3, d4)

# b. Place values
print("\nPlace values:")
print(num,  d1*1000,  d2*100,  d3*10,  d4)

# c. Reverse number
print("\nReverse number:")
print(d4, d3, d2, d1, sep="")

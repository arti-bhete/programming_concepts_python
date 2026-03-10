# find given number is positive ,negative or zero
num = float(input("Enter a number: "))
if num >= 0:
   if num == 0:
       print("number is Zero")
   else:
       print(f"number{num} is Positive number")
else:
   print(f"number {num} is Negative number")

#  OR

# x = float(input("Enter a number: "))
# result = "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
# print(f"number is {result}")

#convert fahrenheit to celsius  and vice versa
#switch 
#choice 1 = fahrenheit to celsius
#choice 2 = celsius to fahreneit 
#if choice1:
F= float (input("enter temperature in fahrenheit:"))
C = (F -32)*5/9
print(f"temperature in celsius={C}")
#celsius to fahrenheit
C=float (input("enter temperature in celsius:"))
F = (C*9/5) + 32
print(f"temperature infahrenheit ={F}")
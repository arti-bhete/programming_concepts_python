# find area and perimeter of the rectangle
length= float(input("enter length of the rectangle:"))
width = float (input("enetr width of the rectangle:"))
area = length * width
#if length<=0 or width<= 0:
 #print(f"dimensions must be greater than 0")
print(f"area of the rectangle = {area}")
perimeter = 2*(length+width)
print(f"perimeter of the rectangle = {perimeter}")
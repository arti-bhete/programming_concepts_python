# find the max of the given number
a= 1006
b = 1306
c = 1227

res = a if (a >= b and a >= c) else(b if b >= c else c)
print(res)
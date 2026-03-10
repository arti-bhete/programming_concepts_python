#  write a function to return simple interest.
# To calculate simple interest, you can use the formula: SI = (P × R × T) / 100
# SI: Stands for simple interest
# P: Represents the principal amount
# R: Represents the interest rate per year
# T: Represents the time in year

# function to calculate simple interest
def simple_interest(p, r, t):
    SI = (p * r * t) / 100
    return SI

# taking input
p = float(input("Enter Principal amount: "))
r = float(input("Enter Rate of interest: "))
t = float(input("Enter Time (in years): "))

# calling function
si = simple_interest(p, r, t)

print("Simple Interest =", si)
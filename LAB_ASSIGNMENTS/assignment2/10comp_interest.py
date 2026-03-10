#  write a function to return compound interest.
# CI = P (1 + r/n) ^ nt
# P - Principal Amount
# r - Rate of interest
# n - Number of times interest compounds in a year
# t - Number of year

# function to calculate compound interest
def compound_interest(P, r, n, t):
    CI = P * (1 + r/n) ** (n*t)
    return CI

# taking input
p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate of Interest: ")) / 100
n = int(input("Enter number of times interest compounds per year: "))
t = int(input("Enter number of years: "))

# calling function
ci = compound_interest(p, r, n, t)

print("Compound Interest =", ci)
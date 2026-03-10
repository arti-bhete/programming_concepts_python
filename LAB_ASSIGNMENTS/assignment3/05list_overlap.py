
a = [1, 2, 3, 4]
b = [3, 5, 6]

# Check for common elements using a loop
common = False
for x in a:
    if x in b:
        common = True
        break

print(common)
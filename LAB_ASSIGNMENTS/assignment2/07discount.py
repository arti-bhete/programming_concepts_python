quantity= float(input("enter the quantity:"))

unit_price=5

total_price= unit_price*quantity

if quantity>50:
    discount=0.15
elif quantity>30:
    discount=0.10
else:
    discount=0.0

final_price= total_price*(1-discount)
print(f"total price= Rs {final_price}")
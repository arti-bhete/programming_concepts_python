# Write a program that prompts the user to input number of calls and calculate the monthly telephone
# bills as per the following rule:
# Minimum Rs. 200 for up to 100 calls.
# Plus Rs. 0.60 per call for next 50 calls.
# Plus Rs. 0.50 per call for next 50 calls.
# Plus Rs. 0.40 per call for any call beyond 200 calls  

calls = int(input("enter the quantity:"))
if calls<=100 :
 print(f"min_bill is {200} ")

elif 101<=calls<=150:
    extra_calls=(calls-100)
    bill= 200+(extra_calls*0.60)
    print(f"bill = {bill}")
elif 151<=calls<=199:
    calls=(calls-150)
    new_bill= 200 +(calls*0.50)+(50*0.60)
    print(f"new_bill = {new_bill}")
else:
        199<=calls>200 
        total_calls=(calls-200)
        total_bill =200+(50*0.60)+(50*0.50)+(total_calls*0.40)
        print(f"total_bill = {total_bill}")
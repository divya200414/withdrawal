balance=5000
amount=int(input("enter the amount"))
if amount<=balance:
    print("transaction successful")
    print("remaining balance is",balance-amount)
elif amount>balance:
    print("Insufficient balance")
else:
    print("Invalid amount") 
           

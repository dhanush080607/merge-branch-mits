balance = 1000
print("The Balance:",balance)
a=0

while a!=3:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Exit")
    
    a = int(input("Enter The Value:"))
    
    if a==1:
        b = int(input("Enter the amount to deposit: "))
        balance = balance + b
        print(balance)
    
    elif a==2:
        b = int(input("Enter the amount to withdraw: "))
        balance = balance - b
        print(balance)
        
    else:
        print("No it must be either 1 or 2")

print("Exit")



https://www.ccbp.in/ai-workshop?utm_source=friday6pm&utm_campaign=MITS-AP&invite_code=TNSDZ4
bill=int(input("Enter the total bill amount : "))
if  bill>1000  and bill<=4999 :
    print(f"your bill amount is {bill*90/100} after discount")
elif bill>=5000 :
    print(f"your bill amount is {bill*80/100} after discount")
else:
    print("Sorry not discount for you..")
print("always welcome.."," visit again..","Have a nice day..")
a="hello bro"
print(a[::-1])
print(a[::1])
print(a.replace(" ",""))
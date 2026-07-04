# // function is used organize code and reuse logic 
# def addition(a,b=12,c=13):
#     return a + b + c
# result = addition(10)
# print(result)  # Output: 35

# def swap(a,b):
#     c=a
#     a=b
#     b=c

# x=5
# y=10
# swap(x,y)
# print(x,y)  # Output: 5 10


def addition():
    a=12
    b=13
    print(a+b)
addition()

def addition(a,b):
    print(a+b)
addition(12,13)

def palindrome(x):
    rev=0
    copy=x
    while x>0:
        rev=rev*10+(x%10)
        x=x//10
    if rev==copy:
        return True
    else : 
        return False
print(palindrome(121))
print(palindrome(234))



#// now 
def addition(a,b):
    print(a+b)
addition(12,36)
addition(a=12,b=36) #positional arguments 
addition(b=36,a=12) #keyword arguments 
# addition(b=36,12) # error because after keyword arguments we cannot use positional arguments 

def addition(a,b,c):
    print(a+b+c)
addition(12,c=78,b=67)

def addition(a,b,c):
    print(a+b+c)
addition(12,13,25)

def addition(a,b,c=12): #default parameter and it can be set as last after that no any paramter will be without default value 
    print(a+b+c)
addition(12,13)

# def addition(a,b=67,c): #error #default parameter not at last 
#     print(a+b+c) 
# addition(10.10,20)

def addition(a,b=67,c=3):
    print(a+b+c)
addition(12,10)









import math
print(math.ceil(4.6))
print(math.ceil(4.6))
print(math.floor(4.6))
print(int(math.sqrt(16)))
print(abs(-7))
a=int(input("Enter first number "))
b=int(input("Enter second number "))
c=int(input("Enter a third number "))
if a==b and b==c :
    print("all are equals ")
elif a==b or b==c or c==a :
    print("two are equal ")
elif a>b and a>c :
    print(f"{a} is the greatest ")
elif b>a and b>c :
    print(f"{b} is greatest")
else :
    print(f"{c} is greatest ")

name="ghAnnath"
print("hello".islower())  # Output: True
print("Hello".islower())  # Output: False 
print(name[0].islower()) #True 
print(name[2].islower()) #False 
print("WORLD".isupper())  # Output: True
print("World".isupper())  # Output: False
print("ABC!".isupper())   # Output: True (symbols are ignored) 
print('g'.islower()) 
text = "Hello World"
# Equivalent to tolower()
print(text.lower())  # Output: "hello world"
# Equivalent to toupper()
print(text.upper())  # Output: "HELLO WORLD"
print('c'.upper()) #C
print('G'.lower()) #g

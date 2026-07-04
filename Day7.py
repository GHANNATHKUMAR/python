a=11
b=3
print(a+b) # 14
print(a-b) # 8
print(a*b)  # 33
print(a/b)  # 3.6666666666666665
print(a//b) # 3
print(a%b)  # 2
print(a**b) # 1331 
b="hello"
# print(a+b) # 11hello No, you cannot directly print a + b in Python using the + operator when a is an integer (int) and b is a string (str). Python is a strongly typed language and does not implicitly convert an integer to a string for concatenation, so attempting to do so will result in a TypeError
print(3*b) # hellohellohello
print("ghanna"+b)
x=2
x+=3
print(x) # 5 
d=10
e=10
print(d==e) # True
print(d!=e) # False
print(d is e) # True same like d==e but it also check the memory location of d and e
print(d is not e) # False 
s=""
print(bool(s)) # False because it is empty string
print(s) # empty string 
s=" "
print(s) # space
print(bool(s)) # True because it is not empty string 
senetence=" The quick is GHANNATHKUMAR"
word="KUMAR"
if word in senetence : # it will check that word is present or not 
    print(f"{word} is in senetnce ")
year=int(input("Enter your year "))
if year%400==0:
    print(f"{year} is a leap year")
elif year%4==0 and year%100!=0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year") 
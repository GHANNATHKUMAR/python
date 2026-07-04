#hello mapping function lecture 11
a=[1,2,3,4,5]
b=list(map(lambda x:x**2,a))
print(b)
def square(x):
    print("Square called")
    print("Value of x is",x)
    return x**2
c=list(map(square,a))
print(c)

a=[2,3,4,5,6]
b=list(map(lambda x:print(x),a)) 
print(b)

c=list(filter(lambda x:print(x),a))
print(c)

sequence=(x**2 for x in range(5))
print(tuple(sequence))


#Comprehensions , map , filter , Zip
def addition(a,b):
    return a+b
print(addition(12,13)) #25

#now using lambda for these small things or functions
addition=lambda x,y:x+y
print(addition(12,123))  #135

square=lambda a:print(a**2)
square(12) #144 

add= lambda x,y:x+y
print(add(12,12)) #24
multiply = lambda x,y,z: x*y*z
print(multiply(1,2,3))




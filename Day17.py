#now we will learn genertaors and decorators  
#generators are a special type of iteartor that generates items one by one instead of storing the entire sequesnce 
name=12 
name="ghanna" 
name=4.6  
print(name)  


#we use generators to saves memory for large datasets 
#and also it is efficient for lazy evaluation (compute values only when needed ) 
def my_generator():
    for i in range(5):
        yield(i) #like return 
gen=my_generator()
print(next(gen)) #0
print(next(gen)) #1 
print(next(gen)) #2 
print(list(gen)) #[3,4]
sequence=(x**2 for x in range(5)) 
print(tuple(sequence))

sequence1=(x**2 for x in range(5)) 
print(next(sequence1)) #0 
print(tuple(sequence1)) #(1, 4, 9, 16) 

#now decorators -> decorator is like decoration on cake 

def say_hello():
    print("hello")
say_hello()

def my_decorator(func):
    def wrapper():
        print("hello i will print before")
        func()
        print("hello i will print after")
    return wrapper  # This is the missing piece!

@my_decorator
def say_hello1():
    print("hello")

say_hello1()
# hello i will print before
# hello
# hello i will print after


def decorate(func):
    def wrapper(a,b):
        print("your 2 numbers addition is ")
        func(a,b)
        print("thank you for giving us ")
    return wrapper
@decorate
def addition(a,b):
    print(a+b)
addition(9,5)
# your 2 numbers addition is
# 14
# thank you for giving us 

def square(x):
    print(" square called")
    print("value of x is ",x)
    return x**2
a=[1,2,3,4,5]
c=list(map(square,a))
print(c)
#  square called
# value of x is  1
#  square called
# value of x is  2
#  square called
# value of x is  3
#  square called
# value of x is  4
#  square called
# value of x is  5
# [1, 4, 9, 16, 25]

a=[1,2,3,4,5]
print(list(map(lambda x:x+2,a))) 
#[3, 4, 5, 6, 7] 

sequence=(x**2 for x in range(5)) 
print(tuple(sequence))

#isinstance is a function used to check if an object is an instance of a specified class ,type or any of its subclass .. it returns true if the check is successful and false otherwise 

x=17
print(isinstance(x,int)) #True 
#int ke jagah list , tuple,dict  bhi rakh sakte ho etc 
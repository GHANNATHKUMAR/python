class Factory:
    a=12 #Attribute 
    def hello(s): # method (function defined inside a class is called method )
        print("hello")
    print("hello i am getting intialized ")
print(Factory.a)

f=Factory() # creating object of class Factory
print(f.a)
f.hello()

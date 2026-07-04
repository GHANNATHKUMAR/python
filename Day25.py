# def hello():
#     print("hello i am a fun ")
# def hello(): #redefine hello so it is wroking  #so overwrite above hello function 
#     print("Hello i  am also a function ")
# hello() #Hello i  am also a function becuase of redfine hello and run that 



# #now 
# class Animal:
#     def speak(self):
#         print("hello i roar ")
# class Bird:
#     name="sparrow"
#     def speak(self):
#         print("hello i tweet")
# obj1=Animal()
# obj2=Bird()
# obj1.speak() #hello i roar 
# obj2.speak() #hello i tweet




# now Method overloading ->In python method overloading not work i. e we can also say methodoverloading  not exists  in python 




# now Method overriding work
#so we will see 
# class Animal:
#     name="lion"
#     def speak(self):
#         print("hello i roar ")
# class Human(Animal):
#     name="Ghannath"
# obj =Human()
# obj.speak() #hello i roar #but now see next 



class Animal:
    name="lion"
    def speak(self):
        print("hello i roar ")
class Human(Animal):
    name="Ghannath"
    def speak(self):
        print("hello i speak not roaring ")
obj =Human()
obj.speak() # hello i speak not roaring , due to overriding 


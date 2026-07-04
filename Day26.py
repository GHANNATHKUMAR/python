from abc import ABC,abstractmethod #REQUIRE FOR CREATING ABSTRACT CLASS AND METHODS 

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
    #we can have multiple abstract methods and we have to use in child class which inherits Animal class , else if you will not use after inherits there will be type error 
class Dog(Animal): #so Dog  is child class of Animal so we have to follow rule , if we will not define sound method then this code will not run becuase abstract method sound has been defined in Animal, so Dog has to follow set of rules.. 
    def sound(self): #so defined 
        print("hello i make woof sound ")
    def hello(self):
        print("I am a dog and woof ")
class cat(Animal):
    def sound():
        print("hello i make mun sound ")
obj=Dog()
obj.hello()
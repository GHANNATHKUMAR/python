# this we can say basic single inheritance 
#class Animal: #parent class or super class
#     def __init__(self, name, species,age):
#         self.name = name
#         self.species = species
#         self.age = age if age is not None else 0

#     def speak(self):
#         return f"{self.name} makes a sound."
#     def info(self):
#         print(f"Name: {self.name}, Species: {self.species}, Age: {self.age}") 
#1 class Human(Animal): #subclass or child class 
#     pass  

# obj1=Animal("Buddy", "Dog",12)
# obj2=Human("Mittens", "Cat",23) no error  fine 

#2 class Human(Animal):  it is same intialize as 1 all things 
#     def __init__(self, name, species, age):
#         super().__init__(name, species, age)
# obj1=Animal("Buddy", "Dog",12)
# obj2=Human("Mittens", "Cat",23) no error fine 


# 2 #multilevel inheritance 
# class Animal: #parent class or super class
#     def __init__(self, name, species,age):
#         self.name = name
#         self.species = species
#         self.age = age if age is not None else 0

#     def speak(self):
#         return f"{self.name} makes a sound."
#     def info(self):
#         print(f"Name: {self.name}, Species: {self.species}, Age: {self.age}") 

# class Human(Animal):
#     def __init__(self, name, species, age,number,bloodgroup):
#          super().__init__(name, species, age)
#          self.number=number
#          self.bloodgroup=bloodgroup

# class Robots(Human): #understood like that first Animal then human come and Then robot come becuase Human has developed Robots
#     def __init__(self, name, species, age, number, bloodgroup,imei):
#         super().__init__(name, species, age, number, bloodgroup)
#         self.imei=imei

# obj1=Animal("Buddy","Dog",12)
# obj2=Human("Mittens", "Cat",23,12,"o+")
# obj3=Robots("Mittens", "Cat",23,17,"n+",13)



#3 multiple inheritance 
# class Animal:
#     name="Lion"
# class Human:
#     name="Ghannath"

# class Robots(Human,Animal): #note that Human class is first parent so super function human ko hi target karega sare chiz human ka hi hog a, and in python itne achhe se mulyiple inheritance kaam nahi akrta , lets see in project and we will level deep underastanding more 
#     pass

# 4.Hierarchichal Inheritance
# class Animal:
#     pass
# class Human(Animal):
#     pass
# class Human(Animal):
#     pass
# class Animal:
#     name="lion"

#     def speak(self):
#         print("lion is roaring "+ self.name)
# # now we will make an object and objext is an instance of a class , and an object can access everything 
# obj=Animal()
# print(obj.name) 
# obj.speak()
# obj.name="zebra"
# print(obj.name) #zebra 
# obj.speak() #now obj has changed its name from lion to zebra 
# print(Animal.name) #lion



# # 2protected 
# class Animal:
#     _name="lion"

#     def _speak(self):
#         print("lion is roaring "+ self.name)
# obj=Animal() 
# print(obj._name) #lion #Accessible 
# obj._name="zebra" 
# print(obj._name) #zebra #note that still changable name # so not working strictly like in java or c++ 
#so both accsessable and changable 


# #3 private . it is important here 
# class Animal:
#     __name="lion"

#     def __speak(self):
#         print("lion is roaring "+ self.name)
# obj=Animal()
# # print(obj.__name) #error becuase we cannot access due to private 
# # obj.speak() #eror , method also privae so we can do private both attributes an dmethods 


#private concept in subclass , can i access ? 
# class Animal:
#     name="lion"

#     def speak(self):
#         print("lion is roaring "+ self.name)
# class Human(Animal):
#     def say():
#         print(f"hello my name is {super().name}")
# obj=Human()
# print(obj.name) #lion
# print(obj.say()) # hello my name is lion 

#but below not accessbile due to private 
# class Animal:
#     __name="lion"

#     def speak(self):
#         print("lion is roaring "+ self.name)
# class Human(Animal):
#     def say():
#         print(f"hello my name is {super().__name}")
# obj=Human()
# # print(obj.name) # so Error AttributeError: 'Human' object has no attribute 'name'
# print(obj.say()) 
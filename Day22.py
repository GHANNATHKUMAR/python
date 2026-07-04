class Animal:
    name="lion" # class attribute 
    def __init__(self,age,color): # constructor it is special method which is called when object of class is created and intializes instance attributes 
        self.age=5  # instance attribute
        self.color="golden" # instance attribute
    def speak(self): #methods  
        print("lion is roaring")
    @classmethod #it is decorator used to define class method , it is like wrapper which wraps the method defined below it
    def  infoormation(cls):
        print("this is class methoids "+"name is "+cls.name)
    @staticmethod # it is decorator used to define static method , it is like wrapper which wraps the method defined below it
    def hello():
        print("hello i am a static method") # static method
obj=Animal("Male","5") # creating object of class Animal , so it is instance of class Animal
print(obj.name) # accessing class attribute using object of class
print(Animal.name) # accessing class attribute using class name
print(obj.age) # accessing instance attribute using object of class
print(obj.color) # accessing instance attribute using object of class
Animal.speak(obj) # calling method using class name
obj.infoormation() # calling class method using object of class 
Animal.infoormation() # calling class method using class name note that in object all methods and attributes are accessible but in class only class attributes and class methods are accessible
obj.speak() # calling method using object of class , speak is objecct method so it can be called using object of class only , and without using object of class it will give error
#note that self is used to access instance attributes instance methods and cls is used to acccess class attributes and class methods but in object both can be accessed but not in class 
#and clas target class attributes and class methods only 
print(obj.name) # accessing class attribute using object of class
print(obj.hello) # it is static method no usse to pass any argument clas or self , and will not target any location 
obj.hello() # calling static method using object of class
Animal.hello() # calling static method using class name







# make a student registration system asked for age , name , roll number , address , phone number,blood group #it is like a basic student management system 
class Student_Registration:
    def __init__(self,age,name,roll_number,address,phone_number,blood_group):
        self.age=age
        self.name=name
        self.roll_number=roll_number
        self.address=address
        self.phone_number=phone_number
        self.blood_group=blood_group
    def display_details(self):
        print("Your name is",self.name+"\n")
        print("Age:",self.age+"\n")
        print("Roll Number:",self.roll_number+"\n")
        print("Address:",self.address+"\n")
        print("Phone Number:",self.phone_number+"\n")
        print("Blood Group:",self.blood_group+"\n")
student1=Student_Registration("20","John Doe","101","123 Main St","555-1234","O+")
student1.display_details()
student2=Student_Registration("22","Jane Smith","102","456 Elm St","555-5678","A-")
student2.display_details()
     



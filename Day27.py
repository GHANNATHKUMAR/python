class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def __str__(self):
        return f"{self.name}  your marks are {self.marks}"
obj=Student("ghannath",95)
print(obj) #without str dunder methods obj location will print , but after dunder method str define your return value will print i.e ghannath your marks are 95

class Shopping:
    def __init__(self,items): #istems isiliye likha hai kyunki yahan pe ham direct array pass kar dunga 
        self.items=items
    def __len__(self):
        return len(self.items)
obj=Shopping(["bread","apple","milk"]) #obj has done shopping for 3 things 
obj2=Shopping(["banana","apple"]) ##obj2 has done shopping for 2 things 
print(len(obj)) #3 , so after called method without calling anything only using dunder method len return 
print(len(obj2)) #2 #so we can call directly called th edunder methods without creating methods 


class NUmbers:
    def __init__(self,number):
        self.number=number
    def __add__(self,custom): #now we can directly return sum using dender method , custom ke jagah kuchh bhi likh sakte ho , so self indicate here first method and custom another , i.e self-> obj,custom->obj2
        return self.number+custom.number
obj=NUmbers(12)
obj2=NUmbers(24)
print(obj.number+obj2.number)
print(obj+obj2) #46 still , so it is benefit #ham objects se result nikalwa rahe hain  


        
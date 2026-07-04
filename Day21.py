#now we will see basic ofoops here 
class Factory:
    def __init__(self,matrial,zips,packet):# constructor so self becuase self target location 
        self.material=matrial
        self.zips=zips
        self.packet=packet
    def showdetails(self):
        print(self.material,self.packet,self.zips)
obj=Factory("leather",3,3)
print(obj.material) #leather 
obj.showdetails() 
obj1=Factory("leather1",5,6)
obj1.showdetails() #leather1 6 5 
                                                         


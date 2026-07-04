#set
#set is also used to store multiple values 
#syntax of set is used {}
#set is also used to store multiple values 
#set is unordered nature so thereis no index points but still , it is mutable 
# but set does not allow duplicate values 
#traverse on the basis of values or can say hash values 
#unordered traversing alwayas 
#no index values so no traversing based on the basis of index
s={10,40,60,"123",12.5,(1,2,3)}
print(s)
a=[12,13,14,15,12.5]
t=set(a)
print(t)
#set we can say it is mutable nature or semimutable nature 
#set methods 
s.add(70) # it can anwhere 
print(s)
s.clear() # renove all th eelements from the set
#.copy in set creates a shallow copy but changes to mutable elements within sets to reflect in both.. 
original_set={1,2,3}
copied_set=original_set.copy()
copied_set.add(4)
print(original_set) #{1, 2, 3} #no change here 
print(copied_set) # {1, 2, 3, 4} 

copied_set.remove(1)
print(original_set) #{1,2, 3} #no change 
print(copied_set) #{2, 3, 4}  #change here so 
b=[10,20,30] #list 
c=b
c.append(50) 
print(b) #[10, 20, 30, 50]  #mutable here integers element inside  #reference copy 
d=b.copy() #shallow copy 
d.append(80) 
print(b) #[10, 20, 30, 50]  #no change shallow copy so depend on elemets also here 

#so total three copy -< refrences copy where chnage will happen 
# and then shallow cop from .copy() and then .ddepcopy 
#  // now methods some that can change 
s1={10,20,30}
s2={30,40,50}
print(s2.difference(s1)) #50,60
print(s2-s1)
s2-=s1

#discard for removing an element 
d={10,20,50,40,60,70}
d.discard(20)
print(d) #{50, 70, 40, 10, 60} 

g={10,20,30,40,50}
h={20,30,45.65,78.97}
print(g & h) #{20, 30} 
#pop() #remove randomly any value 
#isdisjoint 
#issubset
#isupperset
#^ (symmetric difference give)
# | (union)
# & (intersection)
set1={1,2,3}
set2={1,2,3,4,5}
print(set1.issubset(set2)) #True
print(set1.isdisjoint(set2)) #False
print(s1^s2) #{40, 10, 50, 20, 30} 
print(s1|s2)  #{50, 20, 40, 10, 30} 
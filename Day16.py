# now let's see 
#map
#filter
#zip
a=[1,2,3,4]
l=[]
for i in a:
    l.append(i**2)
print(l) #[1, 4, 9, 16] 

#so map is used to apply function to every item of an iterable and return a new iterable 
b=[1,2,3,4]
l=map(lambda x : x**2 , b) 
print(list(l))  #[1, 4, 9, 16]  we used list of l becuase map give object 

def square (x):
    return x**2
x=[1,2,3,4,5]
l1=map(square,x)
print(list(l1))  #[1, 4, 9, 16, 25] 

v=[1,2,3,4,5,6]
p=list(map(lambda x:x**2 , v))
print(p) #[1, 4, 9, 16, 25, 36] 

# for i in range(0,5,1):
#     print(i,end=" ") #0 1 2 3 4 

#Filter 
#filter i sused for filter items from an iterable based on a condition 
#syntax-> filter(function , iterable)
n=[1,2,3,4,5,6,7,8]
l3=[]
for i in n:
    if i%2==0:
        l3.append(i)
print(l3) #[2, 4, 6, 8] 
l4=filter(lambda x : x%2==0,n)
print(list(l4)) #[2, 4, 6, 8] 

l5=list(filter(lambda x : x%2==0, n))
print(l5) #[2, 4, 6, 8] 

#zip 
#purpose -> combine multiple iterables into pairs of elements 
#syntax = zip(iterable1,iterable2,..) #we will not apply any function such as here 
#iterable can be list , tuples , or any also 
#same as zip files compress many things into very small 
#so if we will have 2 to 3 tuples  -> it will compress by doing pairs of elements 
# but here we will not apply any dfunction such as here 
name=["Akarsh","Rahul","Priya"]
ages=[24,2,23]
comp=zip(name ,ages )
print(list(comp)) #[2, 4, 6, 8] 
print(dict(list(comp))) #{} It prints an empty dictionary because the zip object is an iterator, and you already "used it up" in the previous line.


name = ["Akarsh", "Rahul", "Priya"]
ages = [24, 2, 23]
# Convert the zip to a list right away
comp = list(zip(name, ages)) #so zip applied on every iterable  once 
print(comp)        # [('Akarsh', 24), ('Rahul', 2), ('Priya', 23)]
print(dict(comp))  # {'Akarsh': 24, 'Rahul': 2, 'Priya': 23} 

#example 
names = ["Akarsh", "Rahul", "Priya"]
ages = [24, 2, 23]
cities = ["Delhi", "Mumbai", "Bangalore"]

# Zipping 3 lists together
combined = list(zip(names, ages, cities))

print(combined)
# Output: [('Akarsh', 24, 'Delhi'), ('Rahul', 2, 'Mumbai'), ('Priya', 23, 'Bangalore')]


#example
print(list(map(str,[1,2,3]))) #['1', '2', '3'] 
#so map-> apply on every iterable 
#filter-> apply on every iterable and refine based on a condition 
#zip-> compress and apply onece on each corresponding iterable an dmake  lisrt by compressing 


# now list comprehensions 
s=[1,2,3,4,5,6,7,8]
k=[]
for i in a :
    if i%2==0:
        k.append(i)
print(k)
#now see interesting things 
t=[1,2,3,4,5,6,7,8]
l2=[i for i in t if i%2==0] # jisko append larna hai , loop , condition 
print(l2) #[2, 4, 6, 8] 
l3={i for i  in t if i%2==0} #set 
print(l3) #{8, 2, 4, 6}unordered 

l3={i:i**2 for i in a if i%2!=0} #here key and value , loop , condition 
print(l3) #{1: 1, 3: 9}


 


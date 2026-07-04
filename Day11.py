ch='a'
print(ord(ch))# // ascii character of a 

#now data structure 
# list , tuple , dictionary  #inbuilt 
# custom data structure is stack , queueu , linkedlist , trees , grqaph 
# in this course we will look around in-built data structure 
a=[12,67,78] #list 
b=(12,67.56) #tuple
c={12,67,78} #set
person = {
    "name": "Alice",
    "age": 30,
    "role": "Engineer"
} #Dictionary
#there are several algorithm in data structure like searching and sorting algorithms linear , binmary , selection sort , bubble sort , insertion sort , merge sort , quick sort
#treversing the list directly on the basis of values same like string traversing 
s=[3,4,5,6,7,"ghannath",1.34] #list is hetreogeneous naure 
for i in s:
    print(i) 
#deep copy and shallow copy in respect to data structure 
# so list-> is hetreogeneous in nature 
#         ->mutable so that i can change anything also using defined function like append 
#         ->list indexing and slicing we can done 

for i in range(0,len(s),1):
    print(s[i])
s[0]="gh"
print(s[0])

for i in range(len(s)):
    print(s[i],end=" ") #gh 4 5 6 7 ghannath 1.34
print()
for i in s:
    print(i,end="  ")  #gh  4  5  6  7  ghannath  1.34
print()
print(s[:3]) #['gh', 4, 5] 3 is excluding 
#now copy of list 
#Reference copy both value change if one change 
a=[10,20,30,40,50,60]
b=a
b[0]=100
print(a[0]) #100 
print(b[0]) #100 
b[1]=0
print(a[1]) #0 
print(b[1]) #0 

#Shallow copy
#here value of one not change i if   change another 
import copy
d=[10,20,30,40,50,60]
c=a.copy()
c[0]=100
print(c[0]) #100
print(d[0]) #10 

#Deep copy 
import copy
x=[10,20,30,40,50,60]
p=copy.deepcopy(x)
p[0]=100
print(a[0]) #100 
print(p[0]) #100 
#here also changing both 
# so note that the result in the gievn shal;low copy and deep copy in list depend on the eleemnt inside in it i.e intger, tuple, list etc inside a list becuase list is heterogeneous 
# for example we see
v=[[10,20],[30,40]]
b1=v.copy() #change ho jayega due to shallow copy 
b2=copy.deepcopy(v) #no change hoga in original due to deep copy 
b1[0][0]=100
b2[1][0]=200 
print(v[0][0]) #100 #here change  , changed by shallow copy in both array 
print(v[0][1]) #20 here no change , only chnage happened in only b2 by deep copy 
# so shallow copy and deep copyt depend on the element inside it 



#list methods now 
#we can see all list methods by help(list)
#help(list)
m=[10,20,30,40,50,60,70]
#append
m.append(12) 
print(m) # [10, 20, 30, 40, 50, 60, 70, 12]
m.clear() #empty list -> []
m=[10,20,30,40,50,60,70] 
m=[10,20,30,40]  #[10, 20, 30, 40] 
print(m)
m.insert(2,25) #index,value
print(m) #[10, 20, 25, 30, 40]
m.pop() #pop the last elementn #40 
m.pop(0) # pop the element at index 0 
print(m) #[20, 25, 30]
m=[99,10, 20, 30, 40, 50, 60, 70, 12]
m.remove(20) #remove the element 20 of first occurence from left 
m.reverse()
a.sort() 

#we can aslo direct calculate max and min from list 
my_numbers = [42, 17, 88, 3, 55]
# Find the maximum and minimum directly
max_val = max(my_numbers)
min_val = min(my_numbers)
print(f"Maximum: {max_val}") # Output: 88
print(f"Minimum: {min_val}") # Output: 3

#swapping of two elements in python
#using other variables directly also 
g=90
u=89
g,u=u,g
print(g,u)
print("hello","ghannath")

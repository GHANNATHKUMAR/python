#question practice 
def find_allsubset(a):
    b=[[]]
    i=0
    while i<len(a):
        c=[]
        j=i
        while j<len(a):
            c.append(a[j]) #so it will copy an integers and do not cHANGE LATER 
            b.append(c[:])
            j+=1
        i+=1
    return b
a=[12,13,14]
print(find_allsubset(a))


#tuple it is also heterogeneous 
#tuple is imuutable nature 
a=(10,20,30,30,10)
# a[1]=20 #error 
for i in a:
    print(i)
#important to note that here slicing and indexing is sam e as list 
print(a[:3]) #(10, 20, 30) 
print(a) #(10, 20, 30) 
#you can say all methods using help(tuple)
a.count(10) #10 kitna baar aay hai vo count #ans->2
m=()
print(type(m)) #tuple
b=(1)
print(type(b)) #int
c=(1,)
print(type(c)) #tuple


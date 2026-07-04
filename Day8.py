for i in range(1,6,1): #same like start,stops,steps where stops is excluding 
    print("hello")
# print numbers from 34 to 5
for j in range(34,4,-1):
    print(j)

# print factorial of a number 
n=int(input("Enter a number for which you want to calculate factoarial of a number "))
fact=1
if n==0 :
    print(f"our factoaial is {fact}")
else :
    for i in range(1,n+1,1):
        fact=fact*i
    print(f"our factorial of a given number is {fact}")
#apply loop in string for loop 
s="ghannath kumar "
for i in s :
    print(i) # all character is printed 

for i in range(0,len(s),1):
    print(s[i])

for i in range(0,len(s)):
    print(s[i])

for  i in range(len(s)) :
    print(s[i])

#print numbers from 1 to n:
i=1
for i in range(i,10,2):
    print(i) #1 3 5 7 9 

#while loop 
#also break and continue 
#break break the loop 
#continue stops the particular iteration whenever continue is encountered and it will stop the loop 
a=2
for i in range(a,11,1):
    if i==3 :
        continue
    elif i==6:
        break
    else:
        print(a)
a=11
for i in range(1,7,1):
    if i==a:
        break
    else :
        print(a)
else:
    print("break is not encuntered ") #will run  and print because not encountered break anytime 

for i in range(1,7,1):
    if i==2:
        break
    else :
        print(a)
else:
    print("break is not encuntered ") #it will not  run  and no print because  encountered definitely at   2 








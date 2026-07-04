 #  Exception handling , it is used in develop , not in logic building 
 # when we run a program in python there are various exceptions that can be raised like syntax error , name error , zero division error , file not found error , runtime error , compile time error and satck overflow error , index out of bounds error .. 
# so we cannt handle syntax error but if there is no syntax error 
# so we handle exceptions  so that normal flow of program should not stop .. 
# try 
# except 
# else 
#finally 
#raise all are keywords 
print("hello world ")
# print(10/0) #error 

# so how to handle 
a=int(input("enter a"))
b=int(input("enter b")) 
try :
    print(a/b)
except Exception as err:
    print(f"an error has occured as {err}") 
print(a+b) 


a=int(input("enter a"))
b=int(input("enter b")) 
try :
    print(a/b)
except ZeroDivisionError as err: #specific error we mentioned 
    print(f"an error has occured as {err}") 
print(a+b)  

#now else if except will run , else will not run and vice versa 
a=int(input("enter a"))
b=int(input("enter b")) 
try :
    print(a/b) 
except ZeroDivisionError as err: #specific error we mentioned 
    print(f"an error has occured as {err}") 
else :
    print("there was no error.. ") 


#finally block will always execute..
a=int(input("enter a"))
b=int(input("enter b")) 
try :
    print(a/b) 
except ZeroDivisionError as err: #specific error we mentioned 
    print(f"an error has occured as {err}") 
else :
    print("there was no error.. ") 
finally :
    print("i will always execute no matter what !! ")


# raise exception 
try:
    age=int(input("enter an age"))
    if age<18:
        raise Exception("you must be 18 plus")
    print("access grantend , all fine ")
except Exception as e:
    print("Error:  ", e)
#if input of age is 17
# output : Error:L you must be 18 plus



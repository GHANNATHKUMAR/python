# now file handling in python 
# file handling in python , the name suggests that it will deal with files ..
# open() -> first thing is the open file , it accepts two parameters -> first is location of the file and second iss mode of the file 
# mode like "r","a","w","x"  -> read , append(also create if not found)  ,  overwrite , creating a file(and error if already exists.. )
# file ko handle karn ahai toh -> means C-> CREATE , R-> READ , U -> UPDATE , D-> DELETE 

# in same folder , i want to read then read only  file descriptot not must need path 
file = open("class5.py")
print(file.read()) 
# opening ka trika by access different folder file and read   , we need path  
file=open(r"C:\Users\HP\OneDrive\Attachments\java\Assignment_for_independendent_DSA.pdf","r") #it is in read mode 
print(file.read())
file.close()

file=open(r"pull.txt","x") #it is in x mode , i.e a pull.txt file will be created 
file.write("hello this is a sample file that i have created.. ")
file.close()

file=open("push.txt","a")
file.write("hello ghannath babu") 
file.close()

# now in next class we will see a project based on CRUD operations 
# and note that 
with open("class18.py","r") as fs: # so here automatically it will be closed 
    print(fs.read()) 



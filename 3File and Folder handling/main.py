from pathlib import Path
import shutil
import os
def create_folder():
   try:
         name=input("tell your folder name: ")
         p=Path(name)
         p.mkdir()
         print("folder created successfully : ")
   except Exception as err:
       print(f"An error has occureed: {err}")

def read_file_and_folder():
       p=Path("")
       items=list(p.rglob("*")) # now it will all things in File AND FOLDER HANDLING
       for i,v in enumerate(items): # note here enumerate can call both index and  value at same time , i for index and v for value 
            print(f"{i+1}->{v}")

def update_folder():
    try:
     read_file_and_folder() # first we will see what is name of folder 
     oldname=input("Please tell which folder you want to update (name  )")
     p=Path(oldname)
     if(p.exists() and p.is_dir()):
          newname=input("Please tell new name of folder : ")
          newpath=Path(newname) # a new path will created 
          p.rename(newpath) # and renamed 
          print("Path updated successfully .. ")
     else: 
         print("such Folder does not exist .. ")
    except Exception as err:
                 print("An error has occured : {err}")


def delete_folder():
    try:
        # Since you are in the python folder, use the relative name
        name = "random" 
        p = Path(name)
        
        # Verify the folder exists in your current directory
        if p.exists() and p.is_dir():
            # shutil.rmtree deletes the folder and all contents inside
            shutil.rmtree(p) 
            print(f"Folder '{name}' deleted successfully.")
        else:
            print(f"The folder '{name}' was not found in: {Path.cwd()}")
    except Exception as err:
        print(f"An error occurred: {err}")

             
def delete_folder():
    try:
        read_file_and_folder() # first we will see what is name of folder # for removing and all things from folder you have to use shutil.rmtree(directory_path)
        name=input("please tell you folder you want to delete : ")   
        p=Path(name) # first will see from that path exists or not  # if not deleting may be somthing system have high security take no tension 
        if(p.exists() and p.is_dir()):
         # os.rmdir(name) # this will delete only empty folder
         shutil.rmtree(p) # this will delete folder with all content
         print("Folder deleted successfully .. ")
        else:
            print("such Folder does not exist .. ")
    except Exception as err:
         print("An error has occured :{err}")

def create_file():
          try:
            read_file_and_folder()
            name=input("tell your file name ")
            p=Path(name)
            if not p.exists():
                with open(name,'w') as fs:
                        content=input("Please enter what you want to write in that file or document : ")
                        fs.write(content)
                        print("file created successfully... ")
            else:
                print(" sorry this name file already exists .. ")
          except Exception as err:
               print(f"An error has occurd: {err}")

def read_file():
     try:
        read_file_and_folder()
        name=input("Please tell which file you want to read here : ") #give path 
        p=Path(name)
        if p.exists():
            with open(name,'r') as fs:
                content=fs.read()
                print("The content of file is : ",content)
                print("file read successfully ..... ")
        else:
            print("No such file not exists ... ")
     except Exception as err:
          print(f"An error has occured : {err}")
                    
               
def update_file():
     try:
          read_file_and_folder()
          name=input("Please tell me which file you want to update : ")  
          p=Path(name)
          if p.exists():
               print("Options: ")
               print("1.Remaining the file ")
               print("2.For appending some content in file ")
               print("3. For overwriting the file ")
               choice=int(input("Tell your choice: "))
               if choice==1:
                    newname =input("Please tell your newname with extensions :  ") # because for remaining extensions is necessary 
                    newp=Path(newname)
                    if not newp.exists(): # means aagar koi dusra existing file ka name bata diya toh hum rename nahi karenge
                         p.rename(newp)
                         print("File renamed successfully .... ")
                    else:
                            print("Such file name already exists .. ")
               if choice==2:
                    with open(name,'a') as fs:
                         content=input("which content you want to add in that file:->  ")
                         fs.write(" " + content)
                         print("content appended  successfully... ")
               if choice==3:
                    with open(name,'w') as fs:
                         content=input("which content you want to overwrite in that file:->  ")
                         fs.write(content)
                         print("file overwritten successfully... ")
          else:
               print("File does not exist .... ")
     except Exception as err:
          print(f"An error hgas occured: {err}")
def delete_file():
     try:
          read_file_and_folder()
          name=input("Please tell which file you want to delete : ") #give path 
          p=Path(name)
          if p.exists() and p.is_file(): #exists bhi hona chahiye and ek file bhi hona chahiye that can be txt,py etc  
               os.remove(name) # you can delete in same way here also , but for learning purpose i am using os module here ,like p.unlink()
               print("file deleted successfully ..... ")
          else:
               print("No such file not exists ... ")
     except Exception as err:
          print(f"An error has occured : {err}")
while True:
        print("Options: ")
        print("1.Create a Folder ")
        print("2. Read File and Folder: ")
        print("3. Update Folder: ")
        print("4. Delete Folder: ")
        print("5.Create a file ")
        print("6. Read a file ")
        print("7. Update a file ")
        print("8. Delete a file ")
        print("0. Exit the program... ")

        choice=int(input("Please choose your options : "))
        if choice==1:
            create_folder()
        if choice==2:
            read_file_and_folder()
        if choice==3:
            update_folder()
        if choice==4:
            delete_folder()
        # # i have done above crud operations on folder 
        if choice==5:
            create_file()
        if choice==6:
            read_file()
        if choice==7:
            update_file()
        if choice==8:
            delete_file()
        #now i have done this
        if choice==0:
            print("Exiting the program ... ")
            break

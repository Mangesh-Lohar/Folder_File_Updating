
from  pathlib import Path
import os

def folderfile():
    path=Path("")
    items=list(path.rglob("*"))
    for i,item in enumerate (items):
        print(f"{i+1} : {item}")

def createfile():
   try: 
        folderfile()
        name=input("please Inter the file Name :-")
        p=Path(name)
        if not p.exists():
            with open(name,"w")as f:
                data=input("you want enter the data:-")
                f.write(data)
                print(data)
                print("file are create sucsessfully")
        else:
            print("file are allredy created.... ")   
   except Exception as err:
       print(f"exception error found {err}")

def reding():
    try:
        folderfile()
        name=input("Enter name you want read file :-")
        p=Path(name)
        if p.exists() and p.is_file():
            with open(name,"r")as f:
                file_data=f.read()
                print(file_data)
                print("file reading sucssesfully..")
        else:
            print("file are not exists")        
    except Exception as err:
        print(f"exception error2 found{err}")    

def updating():
    try:
        folderfile()
        name=input("Enter which file you updating:-")
        p=Path(name)
        if p.exists() and p.is_file():
            update_data="""
            You can change name of file press 1:-
            you can add data in file press 2 :-
            you are over write data then press 3:-
            """
            print(update_data)
            user=int(input("show me which operation you are perform:-"))
            if user==1:
                user2=input("Enter the new file name:-")
                p2=Path(user2)
                p.rename(p2)
                print("file rename sucssesfully.....")
            elif user==2:
                with open(name,"a")as f:
                    data_add=input("add data to use you further")
                    f.write(" ",+data_add)  
                    print("data are added sucssesfully...")  
            elif user==3:
                with open(name,"w") as f:
                    data_add=input("data you add here")
                    f.write(data_add)
                    print("data are added sucssesfull")
            else:
                print("please show me the valid operation ")          

                
        else:
            print("file are not exists..")
    except Exception as err:
        print(f"the error are showing here....")

def deleting():
    try:
        folderfile()
        name=input("Enter the file name you are deleting ")
        p=Path(name)
        if p.exists() and p.is_file():
            os.remove(name)
            print("file are remove sucssesfully..")
        else :
            print("file are not found here check the filename please")
    except Exception  as err:
        print(f"error are found here {err}")


operation="""
welcome to file_updating project
if you can create new file then press 1:-
if you want to reding of file then press 2:-
if you are updating the file then press 3:-
if you are deleting the file then press 4:-
if you want no any opration perform then press 5:-
"""
print(operation)
res=int(input("Enter you want perform operation :-"))
if res==1:
    createfile()
elif res==2:
    reding()
elif res==3:
    updating()
elif res==4:
    deleting()
else:
    print("invalid choice please try Again")    


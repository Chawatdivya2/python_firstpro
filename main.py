from pathlib import Path








def readfileandfolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1} : {item}")




def creatfile():

 try:
     readfileandfolder()
     name=input("enter your file name:")
     p=Path(name)
     if  not p.exists():
        with open(p,"w") as fs:
           data=input("enter your data:")
           fs.write(data)
        print(f"{name} created successfully")
     else:
        print(f"{name} already exists")

 except Exception as e:
    print("An error occurred:",e)



    






print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

check=int(input("Enter your choice:"))

if check==1:
   creatfile()
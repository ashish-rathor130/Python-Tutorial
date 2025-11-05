import os

def createFile(fileName):
    if os.path.exists(fileName):
        print("File is already Exists!")
    else:
        file = open(fileName+".txt","w")
        file.close()
        print("File is successfully Created!")
      
def writeFile(fileName,message):
    if os.path.exists(fileName+".txt"):
        file = open(fileName+".txt","w")
        file.writelines([message])
        file.close()
        print("file is successfully written!")
    else:
        print("File is not exists!")
    

def deleteFile(fileName):
    if os.path.exists(fileName+'.txt'):
        os.remove(fileName+'.txt')
        print(f"{fileName}.txt file is successfully Deleted!")
    else:
        print("File is not exists!")
        
def readFile(fileName):
    if os.path.exists(fileName+'.txt'):
        file = open(fileName+'.txt','r')
        a = file.read()
        print(a)
        file.close()
    else:
        print("File is not exists!")

while True:
    print("1: create file")
    print("2: write file")
    print("3: read file")
    print("4: delete file")
    
    opt = int(input("Enter the option:"))
    if opt == 1:
        fileName = input("Enter the filename:")
        createFile(fileName)
    elif opt ==2:
        fileName = input("Enter the filename:")
        message = input("Enter the message:")
        writeFile(fileName,message)
    elif opt ==3:
        fileName = input("Enter the filename:")
        readFile(fileName)
    elif opt ==4:
        fileName = input("Enter the filename:")
        deleteFile(fileName)
    else:
        break

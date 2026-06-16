import os
with open("employees.txt",'w') as fs:
    fs.write("Prince , 400000\n")
    fs.write("Priya , 60000\n")
    fs.write("Aarav , 45000\n")
    fs.write("Varun , 670000\n")
    fs.write("Maya , 650000\n")

with open("employees.txt",'r') as fs :
    print("Initial file is ")
    print(fs.read())

with open("employees.txt",'a') as fs:
    fs.write("Pratibha , 43000\n")
    fs.write("Aaditi , 78000")

with open("employees.txt",'r') as fs:
    print("Updated file is :")
    print(fs.read())
    

if os.path.exists("employees.txt"):
    print("File exists..")

else:
    print("File not found..")

os.remove("employees.txt")
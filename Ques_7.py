# set 
students = {"Aryan","Pooja","Muskan","Rohit","Aryan","Muskan"}
print(f"Set of Students {students}")

students.add("Ravi")
students.add("Arnav")

print(f"Set after adding new students {students}")

# dictionary

stu = {
    "Muskan":50,
    "Arnav": 90,
    "Priya":56,
    "Rohit":68
}

for student, marks in stu.items():
    if marks >= 75 :
        print(f"{student} get distinction....")

    elif marks >=60:
        print(f"{student} is pass")

    else :
        print(f"{student} is fail ...")

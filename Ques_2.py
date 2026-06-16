class Person():
    def walk(self):
        print("Many Students are walking..")

    def talk(self):
        print("Many students are talking loudly..")

class Teacher(Person):
    def teach(self):
        print("Teachers loves to teach students ...")

class Student(Person):
    def study(self):
        print("students loves to study and learn new things ")

t = Teacher()
s = Student()

t.walk()
t.talk()
t.teach()

s.walk()
s.talk()
s.study()


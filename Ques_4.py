class InvalidAgeError:
    pass
class InvalidMarksError:
    pass

try :
    
    name = input("Enter your name  ")
    age = int(input("Enter your age "))
    marks = int(input("Enter your marks "))

    if age <15 or age >30 :
        raise InvalidAgeError()
    
    if marks < 0 or marks >100 :
        raise InvalidMarksError()
    
except InvalidAgeError:
    print("Invalid age..")


except InvalidMarksError:
    print("Invalid marks ...")

finally :
    print("Registration done..")
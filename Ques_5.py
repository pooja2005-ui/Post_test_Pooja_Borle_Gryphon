file = input("Enter a file name ..")

try:
    with open(file,'r') as fs :
        lines = fs.readlines()
        if not lines:
            print("file is Empty")

        else:
            print(f"Total number of lines in file: {len(lines)}")

except FileNotFoundError:
    print("File does not exist")

finally :
    print("Opreation Complete.. ")
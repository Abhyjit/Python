student_names = ["ram","bam","kam","pam","Jam"]


try:
    index = int(input("Enter a index to check "))
    print(f"The student name is {student_names[index]}")
except IndexError:
    print("Enter a valid number between 0 to 4")
except ValueError:
    print("Enter a valid input")


# 1. Student Details

name = input("\nEnter student name: ")
age = input("Enter student age: ")
course = input("Enter course: ")

with open("student.txt", "w") as f:
    f.write("Name: " + name + "\n")
    f.write("Age: " + age + "\n")
    f.write("Course: " + course + "\n")

print("\nStored details:")
with open("student.txt", "r") as f:
    print(f.read())


# 2. Multiple Lines

with open("notes.txt", "w") as f:
    f.write("hello \n")
    f.write("how are you \n")
    f.write("Exceptions stop c\n")
    f.write("Lists hold many values.\n")
    f.write("Practice every day.\n")

with open("notes.txt", "r") as f:
    lines = f.readlines()

print("Sentences in notes.txt:")
for line in lines:
    print(line.strip())

print("Total number of lines:", len(lines))
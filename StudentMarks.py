class Student_marks:
    __name = ""
    __marks = 0
    def __init__(self,name,marks):
        self. __name = name
        self.__marks = marks
    def update_marks(self):
        self.__marks += int(input("Enter the additional marks "))
        return self.__marks
    def display_details(self):
        print("The student name is ",self.__name)
        print("THe student Marks is ",self.__marks)
class Maths_Students_marks(Student_marks):
    total_marks = 0

    def update_marks(self):
        self.total_marks = super().update_marks()
        self.total_marks += int(input("Enter the maths mark "))
    def display_details(self):
        super().display_details()
        print("the total marks + maths is ",self.total_marks)


student1_marks_plus_Maths = Maths_Students_marks(input("Enter the students name "),int(input("enter the marks ")))
student1_marks_plus_Maths.update_marks()
student1_marks_plus_Maths.display_details()
    

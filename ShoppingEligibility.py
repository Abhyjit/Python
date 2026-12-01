Eligibile_amount = 2000
Members_List = ["abhy","subhy","Ram","Kannan"]

name = input("Enter your name ")
Shopping_amount =int(input("Enter the total shopping amount "))

if(Shopping_amount> Eligibile_amount and Members_List.__contains__(name)):
    print("The user is eligible for discount")
else:
    print("The user is not eligible for discount")    


#2 Student Exam Eligibility

Attendance_percentage = int(input("Enter the student's attendance percentage "))
internal_marks = int(input("enter the internal marks "))

if(Attendance_percentage >= 75 and internal_marks >= 40):
    print("The user is eligible for exams")
else:
    print("Not elgigble for exams")
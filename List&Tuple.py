#1 List student marks management
student_marks =[]

for i in range(5):
    mark = int(input("Enter the marks "))
    student_marks.append(mark)

print("The marks are ",student_marks)

new_student_mark = int(input("enter the new student mark "))
student_marks.append(new_student_mark)

student_marks.insert(1,51)
print("The marks are after insert",student_marks)
student_marks.remove(51)
print("The marks after remove ",student_marks)

print("The highest mark is ",max(student_marks))
print("The lowest marks is ",min(student_marks))

total_marks = sum(student_marks)
avg_marks = total_marks/len(student_marks)
count =0 
for i in student_marks:
    if(i>75):
        count += 1
    
print("the total students who crossed 75% ",count)


for i in student_marks:
    if(i>=50):
        print("Student's mark above 50% ",i)

#2 tuple shopping cart management

shop_container = ("Mobile","Tablet","TV","Microwave","Laptop","Laptop")

print("The shop cart items are ",shop_container)

print("The first item ",shop_container[0])
print("The last item ",shop_container[4])
print("The first 3 items ",shop_container[0:3] )

Input = input("Enter a item ")

if Input in shop_container:
    print("The entered item is in list")
else:
    print("The entered item doesnt exist in list")

print("The laptop is added is ",shop_container.count("Laptop"),"times")

print("The TV is added in the ", shop_container.index("TV"), "Position")

new_Items = ("Airfrier","Desktop")

new_List = shop_container + new_Items

print(new_List)
print(new_List * 2)

for i in new_List:
    print(i)
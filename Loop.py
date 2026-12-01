#1 print even numbers

for i in range( 1,50):
    if(i%2 == 0):
        print(i)

#2 multiples of 30

for i in range (1,30):
    if(i%3 == 0):
        continue
    else:
        print(i)

#3 stop at a number

number = int(input("Enter a number "))

for i in range(1,number):   
    if(i == 15):
        print(i)
        break
    print(i)


#4 positive and negative numbers

count = 0
while (count <10):
    number = int(input("Enter a number "))
    if(number > 0):
        print("Entered number is positive ")
    elif( number == 0):
        print("Thank you ")
        break
    else:
        print("Entered number is negative ")
    count += 1
    
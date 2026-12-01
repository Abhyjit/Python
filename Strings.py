first_name = input("Enter First name ")
last_name = input("Enter the last name ")
combined_name = first_name + " " + last_name
print("The full name is",combined_name)
print("The name in uppercase is ",combined_name.upper())
print("The name in lowercase is ",combined_name.lower())
print("the length of the name is ",len(combined_name))
length = len(combined_name)
for i in combined_name:
    if(i == " "):
        continue
    print(i)

if combined_name[0] == "M":
    print("The name stats with M")

print("The first 3 characters are",combined_name[0:3])
print("The last 3 characters are",combined_name[length-3:length])
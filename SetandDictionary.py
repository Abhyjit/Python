#1
set_numbers = set()
for i in range(10):
    num = int(input(f"Enter the {i+1} number: "))
    set_numbers.add(num)

print("unique numbers are", set_numbers)

new_num = int(input("enter a number to add: "))
set_numbers.add(new_num)
print(set_numbers)

rem = int(input("Enter number to remove "))
set_numbers.discard(rem)
print("after removing", set_numbers)

check_integer = int(input("Enter the number to check "))
if check_integer in set_numbers:
    print(f"{check_integer} is in the set")
else:
    print(f"{check_integer} is not in the list")

set2 = {5, 10, 15, 20, 25}
print("second set", set2)

print("union", set_numbers.union(set2))
print("intersection", set_numbers.intersection(set2))
print("difference", set_numbers - set2)

print("total unique numbers", len(set_numbers))

#2
emp = {
    "id": 101,
    "name": "abhy",
    "age": 22,
    "department": "IT",
    "salary": 60000
}

print(emp)

print("Name ", emp["name"])
print("Salary ", emp["salary"])

emp["experience"] = 3
print(emp)

emp["salary"] = 35000
print("updated salary", emp["salary"])

emp.pop("age")
print("after removing age", emp)

print(emp.keys())
print(emp.values())

for key, value in emp.items():
    print(key, ":", value)

if "department" in emp:
    print("department key is there")
else:
    print("department not found")
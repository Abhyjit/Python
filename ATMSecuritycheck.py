balance = 0
def check_pin(entered_pin):
    correct_pin = 1234
    if(entered_pin == correct_pin):
        return True
    else:
        return False

def bank_action(action_type,entered_pin):
     result =  check_pin(entered_pin)
     if(result == True):
         if(action_type == "balance"):
             print("your balance ",balance)
         elif(action_type == "withdraw"):
             print("You can do a withdraw but your balance is 0")
         else:
             print("Invalid action")
     else:
         print("Access denied")

action = input("Enter your action ")
pin = int(input("Enter your secure pin"))

bank_action(action,pin)
       
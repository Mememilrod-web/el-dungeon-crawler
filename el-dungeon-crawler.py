title = """
████          ████   █   █  █   █   ███   █████   ███   █   █  
█   █         █   █  █   █  ██  █  █      █      █   █  ██  █  
█   █  █████  █   █  █   █  █ █ █  █ ███  ████   █   █  █ █ █  
█   █         █   █  █   █  █  ██  █   █  █      █   █  █  ██  
████          ████    ███   █   █   ███   █████   ███   █   █  

█████████████████████████████████████████████████████████████
"""
import Functions
import random 
st=input("Would you like to start?: ")
if st == "yes":
    Functions.print_title(title)
else:
    print("Bro don't wanna play. Craz.")

name=input("What is your name?: ")
healthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
strengthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
intellegencevalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
print(f"Here are your stats, {name}:")
print(f"Health: {healthvalue}")
print(f"Strength: {strengthvalue}")
print(f"Intellegence: {intellegencevalue}")
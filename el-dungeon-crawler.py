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
    name=input("What is your name?: ")
    healthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    strengthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    intellegencevalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    Functions.print_slow(f"Here are your stats, {name}: Health: {healthvalue}. Strength: {strengthvalue}. Intelligence: {intellegencevalue}.")
    i=0
    while True:
        room=random.randint(1,3)
        direction=random.randint(1,3)
        if room==1:
            if direction==1:
                Functions.print_slow("there is a room to your left")
            elif direction==2:
                Functions.print_slow("there is a room infront of you")
            else:
                Functions.print_slow("there is a room to your right")
        elif room==2:
            if direction==1:
                Functions.print_slow("there are rooms to your left and infront of you")
            elif direction==2:
                Functions.print_slow("there are rooms to your right and infront of you")
            else:
                Functions.print_slow("there are rooms to your left and your right")
        else:
            Functions.print_slow("there are rooms in every direction")
        choose=input("What would you like to do?:")
        inventory=[]
        if choose=="inventory":
            Functions.print_slow("you opened your inventory")
            if len : inventory==0
            Functions.print_slow("your inventory is currently empty")
        else:
            Functions.print_slow(f"your inventory has {len : inventory} items in it")
            
        

else:
    print("Bro don't wanna play. Craz.")


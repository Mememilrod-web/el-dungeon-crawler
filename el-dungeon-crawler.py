inventory=[]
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
import Items
st=input("Would you like to start? Write yes if so: ")
if st == ("yes"):
    Functions.print_title(title)
    name=input("What is your name?: ")
    healthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    strengthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    intellegencevalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    Functions.print_slow(f"Here are your stats, {name}: Health: {healthvalue}. Strength: {strengthvalue}. Intelligence: {intellegencevalue}.\n")
    i=0
    Functions.print_slow(f"you have recieved a {Items.chosen_weapon.type}\n")
    inventory.append(Items.chosen_weapon.type)
    while True:
        room=random.randint(1,3)
        direction=random.randint(1,3)
        if room==1:
                if direction==1:
                    Functions.print_slow("there is a room to your left\n")
                    break
                elif direction==2:
                    Functions.print_slow("there is a room infront of you\n")
                    break
                else:
                    Functions.print_slow("there is a room to your right\n")
                    break
        elif room==2:
                if direction==1:
                    Functions.print_slow("there are rooms to your left and infront of you\n")
                    break
                elif direction==2:
                    Functions.print_slow("there are rooms to your right and infront of you\n")
                    break
                else:
                    Functions.print_slow("there are rooms to your left and your right\n")
                    break
        else:
            Functions.print_slow("there are rooms in every direction\n")
            break



    while True:
        choose=input("What would you like to do?:\n")
        capacity=5
        if choose=="inventory":
            Functions.print_slow("you opened your inventory\n")
            if len(inventory)==0:
                Functions.print_slow("your inventory is currently empty\n")
            else:
                Functions.print_slow(f" -Inventory: {len(inventory)}/{capacity}-\n")
                for i, item in enumerate(inventory, start=1):
                    print(i, item)
            itemremove=input("would you like to remove a item from your inventory?")
            if itemremove == "yes":
                itemnumber=int(input("enter the number of item you would like to remove"))
                if itemnumber > len(inventory):
                    inventory.remove(itemnumber)
                else:
                    Functions.print_slow("you dont have that item stored")



            
            


else:
    print("Bro don't wanna play, broGoonnt.")

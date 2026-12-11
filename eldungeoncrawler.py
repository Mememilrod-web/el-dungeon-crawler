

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
import rooms
from rooms import rum
from rooms import currentroom
from Functions import inventory
from Functions import handslot
Functions.print_slow("Would you like to start? Write yes if so: \n")
st=input()
if st == ("yes"):
    Functions.print_title(title)
    Functions.print_slow("What is your name?: \n")
    name=input()
    healthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    strengthvalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    intellegencevalue=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6))
    Functions.print_slow(f"Here are your stats, {name}: Health: {healthvalue}. Strength: {strengthvalue}. Intelligence: {intellegencevalue}.\n")
    Functions.print_slow(f"you have recieved a {Items.chosen_weapon.type}\n")
    handslot.append(Items.chosen_weapon.type)
    handitem=handslot[0]
    # while True:
    #     room=random.randint(1,3)
    #     direction=random.randint(1,3)
    #     if room==1:
    #             if direction==1:
    #                 Functions.print_slow("there is a room to your left\n")
    #                 break
    #             elif direction==2:
    #                 Functions.print_slow("there is a room infront of you\n")
    #                 break
    #             else:
    #                 Functions.print_slow("there is a room to your right\n")
    #                 break
    #     elif room==2:
    #             if direction==1:
    #                 Functions.print_slow("there are rooms to your left and infront of you\n")
    #                 break
    #             elif direction==2:
    #                 Functions.print_slow("there are rooms to your right and infront of you\n")
    #                 break
    #             else:
    #                 Functions.print_slow("there are rooms to your left and your right\n")
    #                 break
    #     else:
    #         Functions.print_slow("there are rooms in every direction\n")
    #         break

    while True:
        Functions.print_slow("What would you like to do?: \n")
        choose=input()
        if choose=="inventory":
            Functions.open_inventory(inventory,handslot)
        
        elif choose=="show player":
            rooms.show_status
            Functions.print_slow(f" -Inventory: {len(inventory)}/5-\n")
            for i, item in enumerate(inventory, start=1):
                print(i, item)
            Functions.print_slow(f" -Equipped item-\n")
            for b, itemequipped in enumerate(Functions.handslot, start=1):
                print(b, itemequipped)
            Functions.print_slow(f"Name: {name}. Stats: Health: {healthvalue}. Strength: {strengthvalue}. Intelligence: {intellegencevalue}\n")
        
        elif choose=="exit":
            Functions.print_slow("are you sure?(yes/no)\n")
            exit=input()
            if exit=="yes":
                Functions.print_slow("you have exited the game\n")
                break
            elif exit=="no":
                Functions.print_slow("you stayed in the game\n")

        elif choose=="rooms":
            rooms.main(inventory,rum,currentroom)
                
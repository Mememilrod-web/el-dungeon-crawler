inventory=["ball","rope","thing","gun","mirage 2000"]
handslot=[]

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
    handslot.append(Items.chosen_weapon.type)
    handitem=handslot[0]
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
        choose=input("What would you like to do?:")
        capacity=5
        if choose=="inventory":
                Functions.print_slow("your inventory is open\n")
                Functions.print_slow(f" -Inventory: {len(inventory)}/{capacity}-\n")
                for i, item in enumerate(inventory, start=1):
                        print(i, item)
                while True:
                        controls=input("inventory command: ")
                        if controls=="close inventory":
                            Functions.print_slow("you have closed your inventory \n")
                            break
                        elif controls=="drop item":
                            itemnumber=(input("enter the name of item you would like to remove: "))
                            inventory.remove(itemnumber)
                            Functions.print_slow(f"{itemnumber} was dropped\n")
                        elif controls=="show inventory":
                            Functions.print_slow(f" -Inventory: {len(inventory)}/{capacity}-\n")
                            for i, item in enumerate(inventory, start=1):
                                print(i, item)
                        elif controls=="equip item":
                            if len(inventory)==0:
                                Functions.print_slow("you do not have any items to equip\n")
                            elif len(handslot)==1:
                                Functions.print_slow("your hand is full, you may not eqiup an item\n")
                            else:
                                equip=input("enter the name of the item you want to equip: ")
                                Functions.print_slow(f"you have equipped {equip}\n")
                                inventory.remove(equip)
                                handslot.append(equip)
                        elif controls=="unequip item":
                            if len(inventory)==5:
                                Functions.print_slow("your inventory is full, you may not unequip a item\n")
                            else:
                                Functions.print_slow(f"you have unequipped {handitem}\n")
                                handslot.remove(handitem)
                                inventory.append(handitem)
                        elif controls=="help":
                            controls=["close inventory - closes inventory","drop item - allows you to drop a item","show inventory - shows your inventory",
                                      "help - opens this","equip item - moves item from inventory to hand","unequip item - moves item from hand to inventory"]
                            Functions.print_slow(" -Inventory controls-\n")
                            for a, binds in enumerate(controls, start=1):
                                print(a, binds)
        elif choose=="show player":
            Functions.print_slow(f" -Inventory: {len(inventory)}/{capacity}-\n")
            for i, item in enumerate(inventory, start=1):
                print(i, item)
            Functions.print_slow(f" -Equipped item-\n")
            for b, itemequipped in enumerate(handslot, start=1):
                print(b, itemequipped)
            Functions.print_slow(f"Name: {name}. Stats: Health: {healthvalue}. Strength: {strengthvalue}. Intelligence: {intellegencevalue}\n")



else:
    print("Bro don't wanna play, broGoonnt.")
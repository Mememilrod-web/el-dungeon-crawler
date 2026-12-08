import time
inventory=["ball","rope","thing","gun","mirage 2000"]
handslot=[]

def print_slow(str): #skapar ett "print_slow" kommand
  for letter in str: #för en bokstav i en string: printa bokstaven med end="" som kontrolerar vad som printas i slutet
    print(letter, end="", flush=True), #flush tvingar buffrad data ut ur memory temporärt
    time.sleep(.05) #en klocka som har en konstant tidsmultiplier
  print 



def print_title(str):
  for letter in str:
    print(letter, end="", flush=True),
    time.sleep(.003)





def open_inventory(inventory, handslot, capacity=5):

    def show_inventory():
        print_slow(f" -Inventory: {len(inventory)}/{capacity}-\n")
        for i, item in enumerate(inventory, start=1):
            print(i, item)
        print_slow(f" -Equipped item-\n")
        for b, itemequipped in enumerate(handslot, start=1):
          print(b, itemequipped)

    help_text = ["close inventory - closes inventory",
        "drop item - allows you to drop a item",
        "show inventory - shows your inventory",
        "help - opens this",
        "equip item - moves item from inventory to hand",
        "unequip item - moves item from hand to inventory",]

    print_slow("your inventory is open\n")
    show_inventory()

    while True:
        print_slow("inventory command:\n")
        controls = input()

        if controls == "close inventory":
            print_slow("you have closed your inventory \n")
            break

        elif controls == "drop item":
            print_slow("enter the name of item you would like to remove: \n")
            item_name = input()
            if item_name in inventory:
                inventory.remove(item_name)
                print_slow(f"{item_name} was dropped\n")
            else:
                print_slow(f"your inventory does not contain {item_name}\n")

        elif controls == "show inventory":
            show_inventory()

        elif controls == "equip item":
            if len(inventory) == 0:
                print_slow("you do not have any items to equip\n")
            elif len(handslot) == 1:
                print_slow("your hand is full, you may not equip an item\n")
            else:
                print_slow("enter the name of the item you want to equip:\n")
                equip = input()
                if equip in inventory:
                    inventory.remove(equip)
                    handslot.append(equip)
                    print_slow(f"you have equipped {equip}\n")
                else:
                    print_slow(f"you do not have {equip}\n")
        elif controls == "unequip item":
            if len(handslot) == 0:
                print_slow("you have nothing in your hand to unequip\n")
            elif len(inventory) >= capacity:
                print_slow("your inventory is full, you may not unequip a item\n")
            else:
                handitem = handslot.pop(0)
                inventory.append(handitem)
                print_slow(f"you have unequipped {handitem}\n")
        elif controls == "help":
            print_slow(" -Inventory controls-\n")
            for a, bind in enumerate(help_text, start=1):
                print(a, bind)

        else:
            print_slow(f"{controls} isn't a valid command, you may input 'help' to see controls\n")




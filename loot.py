import math
import random

class loot:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        
loot_list = [loot("Sword"), loot("Axe"), loot("Bow n'quiver"), loot("shield"), loot("chainmail armour"), loot("potion o'harming")] #lista av loot man kan få

chosen_loot = random.choice(loot_list)
st=input("You've found a loot chest! Do you want to open it?: ") #en str input där om användaren säger "yes" då öppnars kistan annars lämna
if st == ("yes"):
    print(f"You've recieved a: {chosen_loot.type} with strength: {chosen_loot.strength}")
else:
    print("You've left the chest behind")
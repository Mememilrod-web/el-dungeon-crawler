import math
import random

class loot:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        
loot_list = [loot("Sword"), loot("Axe"), loot("Bow n'quiver")]

chosen_loot = random.choice(loot_list)
st=input("You've found a loot chest! Do you want to open it?: ")
if st == ("yes"):
    print(f"You've recieved a: {chosen_loot.type} with strength: {chosen_loot.strength}")
else:
    print("You've left the chest behind")
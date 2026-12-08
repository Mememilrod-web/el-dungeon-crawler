import math
import random

class weapon:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        
weapon_list = [weapon("sword"), weapon("axe"), weapon("bow n'quiver"), weapon("shield"), weapon("chainmail armour"), weapon("potion o'harming")]

chosen_weapon = random.choice(weapon_list)
# Please add items and such into rooms.py and make sure it works
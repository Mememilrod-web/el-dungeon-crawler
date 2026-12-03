import math
import random

class weapon:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        
weapon_list = [weapon("Sword"), weapon("Axe"), weapon("Bow n'quiver")]

chosen_weapon = random.choice(weapon_list)

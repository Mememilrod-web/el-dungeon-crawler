import math
import random

class weapon:
    def __init__(self, type):
        self.type = type
    

weapon_list = [weapon("Sword"), weapon("Axe"), weapon("Bow_n_quiver")]

chosen_weapon = random.choice(weapon_list)
print(chosen_weapon.type)
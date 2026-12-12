import math
import random

class weapon:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(3,7)+7)




weapon_list = [weapon("sword"), weapon("axe"), weapon("bow n'quiver"), weapon("shield"), weapon("chainmail armour"), weapon("potion o'harming")]
handitemrandom=[weapon("sword"), weapon("axe"), weapon("bow n'quiver")]
def random_weapon():
    return random.choice(weapon_list)
# chosen_weapon = random_weapon()
# Please add items and such into rooms.py and make sure it works
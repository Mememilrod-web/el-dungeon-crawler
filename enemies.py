import math
import random

class enemy:
    def __init__(self, type):
        self.type = type
    

enemy_list = [enemy("Witch"), enemy("Knight"), enemy("Archer"), enemy("Dungeon_Spider")]

chosen_enemy = random.choice(enemy_list)
print(chosen_enemy.type)
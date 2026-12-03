import math
import random

class enemy:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        self.health = (random.randint(1,6))
        self.intelligence = (random.randint(1,6))
    

enemy_list = [enemy("Witch"), enemy("Knight"), enemy("Archer"), enemy("Dungeon Spider")]

chosen_enemy = random.choice(enemy_list)
print(chosen_enemy.type)
print("strength:", chosen_enemy.strength)
print("health:", chosen_enemy.health)
print("intelligence:", chosen_enemy.intelligence)
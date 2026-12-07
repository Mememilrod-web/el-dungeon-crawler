import math
import random

class enemy: #skapar fiende klassen
    def __init__(self, type): #__init__ skapar en instans från en klass automatiskt
        self.type = type #lägger till olika statistik till fienden
        self.strength = (random.randint(1,6))
        self.health = (random.randint(1,6))
        self.intelligence = (random.randint(1,6))
    

enemy_list = [enemy("Witch"), enemy("Knight"), enemy("Archer"), enemy("Dungeon Spider")] #en lista med fiender

chosen_enemy = random.choice(enemy_list)
print(chosen_enemy.type)
print("strength:", chosen_enemy.strength)
print("health:", chosen_enemy.health)
print("intelligence:", chosen_enemy.intelligence)
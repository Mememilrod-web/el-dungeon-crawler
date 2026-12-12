import math
import random

class enemy: #skapar fiende klassen
    def __init__(self, type): #__init__ skapar en instans från en klass automatiskt
        self.type = type #lägger till olika statistik till fienden
        self.strength = (random.randint(1,6))
        self.health = (random.randint(1,6))
        self.intelligence = (random.randint(1,6))

class boss:
    def __init__(self, type):
        self.type=type
        self.strength = 12
        self.health = 150

enemy_list = [enemy("Witch"), enemy("Knight"), enemy("Archer"), enemy("Dungeon Spider"),] #en lista med fiender
boss_list = [boss("D-NIGHT")]

def random_enemy():
    return random.choice(enemy_list)
chosen_enemy = random.choice(enemy_list)

boss_enemy=(boss_list[0])

def bossbattle():
    boss_enemy=(boss_list[0])
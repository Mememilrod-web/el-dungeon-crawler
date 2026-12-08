

import sys #gör så att du kan tala med kommando tolken direkt i python
import random
import time
import math
import enemies
import Functions
from Functions import inventory
from Functions import handslot
def return_order():
    return random.randint(1 ,2)

class battle: #skapar stridsklass
    def __init__(self, type): #__init__ skapar en instans från en klass automatiskt
        self.type = type #lägger till olika statistik/typer till strid
        self.player
        self.enemy
        self.player_health
        self.enemy_health
        self.player_attacks
        self.enemy_attacks
        self.player_defends
        self.enemy_defends
        
        while self.player_health > 0 and self.enemy_health > 0:
            self.player_attacks() and self.enemy_defends()
            self.enemy_attacks() and self.player_defends()

game_on = True

while game_on:
    choice = input("Choose the following; inventory, attack, defend, exit: ")
    if choice == "inventory":
        Functions.open_inventory(inventory,handslot)
    elif choice == "attack":
        print("Attacking")

    elif choice == "defend":
        print("Defending")

    elif choice == "exit":
        print("You're exiting the battle")
        break

    else:
        print("That wasn't a valid command.")
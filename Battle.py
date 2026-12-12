import random
level=1
player_health=(random.randint(1,6)+random.randint(1,6)+random.randint(1,6)+100)
from Items import handitemrandom
import Functions
from enemies import chosen_enemy
from enemies import boss_enemy
from Functions import inventory, handslot
def equipped():
    return handslot[0] if handslot else None


def battle(chosen_enemy,player_health,level):
    newplayerhealth=player_health*level
    newenemyH=chosen_enemy.health*level
    newenemyI=chosen_enemy.intelligence*level
    newenemyS=chosen_enemy.strength*level

    Functions.print_slow(f"{chosen_enemy.type}\n")
    Functions.print_slow(f"strength: {chosen_enemy.strength*level}\n")
    Functions.print_slow(f"health: {chosen_enemy.health*level}\n")
    Functions.print_slow(f"intelligence: {chosen_enemy.intelligence*level}\n")
    weapon=equipped()
    while True:
        Functions.print_slow("Choose one of the following: inventory, attack, defend, exit, help\n")
        choice=input()
        if choice=="inventory":
            Functions.open_inventory(inventory,handslot)
        elif choice=="attack":
            if weapon is None:
                damage=1
                Functions.print_slow(f"you have nothing equipped and deal 1 damage to {chosen_enemy.type}\n")
            else:
                damage=weapon.strength*level
                Functions.print_slow(f"you hit the {chosen_enemy.type} with {weapon.type} for {damage} damage\n")

            newenemyH = newenemyH-damage

            if newenemyH<=0:
                Functions.print_slow(f"you have killed the {chosen_enemy.type}\n")
                level=level+1
                break
            else:
                Functions.print_slow(f"{chosen_enemy.type} still has {newenemyH} health left\n")
                newplayerhealth=newplayerhealth-newenemyS
                Functions.print_slow(f"{chosen_enemy.type} hits you dealing {newenemyS} damage! you have {newplayerhealth} health left\n")
                if newplayerhealth<=0:
                    Functions.print_slow("you died!\n")
                    break
        elif choice=="defend":
            defend=random.randint(1,2)
            print(defend)
            Functions.print_slow("choose a number between 1-2 to defend\n")
            defendchoice=int(input())
            if defendchoice==defend:
                damage=weapon.strength*level*3
                newenemyH=newenemyH-damage
                Functions.print_slow(f"you hit the {chosen_enemy.type} with {weapon.type} for {damage} damage\n")
                if newenemyH<=0:
                    Functions.print_slow(f"You have killed {chosen_enemy.type}\n")
                    level=level+1
                    break
                else:
                    Functions.print_slow(f"{chosen_enemy.type} has {newenemyH} health left")
                    newplayerhealth=newplayerhealth-newenemyS
                    if newplayerhealth<=0:
                        Functions.print_slow("you died!\n")
                        break

            else:
                Functions.print_slow("you chose the wrong number!\n")
                newenemyS=newenemyS*2
                newplayerhealth=newplayerhealth-newenemyS
                Functions.print_slow(f"{chosen_enemy.type} hits you dealing {newenemyS} damage to your health! you have {newplayerhealth} health left!\n")
                if newplayerhealth<=0:
                    Functions.print_slow("you died!\n")
                    break
        elif choice=="exit":
            Functions.print_slow("you have exited the battle\n")
            break
        elif choice=="help":
            Functions.print_slow("The controls are defend-to defend, attack-to attack, inventory-to open inventory, exit-to exit battle\n")


def bossbattle(boss_enemy,player_health,level):
    newplayerhealth=player_health*level
    newbossH=boss_enemy.health*level
    newbossS=boss_enemy.strength*level
    Functions.print_slow(f"{boss_enemy.type}\n")
    Functions.print_slow(f"strength: {(boss_enemy.strength)*level}\n")
    Functions.print_slow(f"health: {(boss_enemy.health)*level}\n")
    weapon=equipped()
    while True:
        Functions.print_slow("Choose one of the following: inventory, attack, defend, exit, help\n")
        choice=input()
        if choice=="inventory":
            Functions.open_inventory(inventory,handslot)
        elif choice=="attack":
            if weapon is None:
                damage=1
                Functions.print_slow(f"you have nothing equipped and deal 1 damage to {boss_enemy.type}\n")
            else:
                damage=weapon.strength*level
                Functions.print_slow(f"you hit {boss_enemy.type} with {weapon.type} for {damage} damage\n")

            newbossH = newbossH-damage

            if newbossH<=0:
                Functions.print_slow(f"you have killed the {boss_enemy.type}\n")
                level=level+1
                break
            else:
                Functions.print_slow(f"{boss_enemy.type} still has {newbossH} health left\n")
                newplayerhealth=newplayerhealth-(newbossS)
                Functions.print_slow(f"{boss_enemy.type} hits you dealing {newbossS} damage! you have {newplayerhealth} health left\n")
                if newplayerhealth<=0:
                    Functions.print_slow("you died!\n")
                    break
        elif choice=="defend":
            defend=random.randint(1,2)
            print(defend)
            Functions.print_slow("choose a number between 1-2 to defend\n")
            defendchoice=int(input())
            if defendchoice==defend:
                defenddamage=weapon.strength*level*3
                newbossH=newbossH-defenddamage
                Functions.print_slow(f"you hit {boss_enemy.type} with {weapon.type} for {defenddamage} damage\n")
                if newbossH<=0:
                    Functions.print_slow(f"You have killed {boss_enemy.type}\n")
                    level=level+1
                    break
                else:
                    # Functions.print_slow(f"{boss_enemy.type} still has {newbossH} health left!\n")
                    # newplayerhealth=newplayerhealth-newbossS
                    # Functions.print_slow(f"{boss_enemy.type} hits you dealing {newbossS} damage to your health! you have {newplayerhealth} health left!\n")
                    if newplayerhealth<=0:
                        Functions.print_slow("you died!\n")
                        break
            else:
                Functions.print_slow("you chose the wrong number!\n")
                newbossS=newbossS*2
                newplayerhealth=newplayerhealth-newbossS
                Functions.print_slow(f"{boss_enemy.type} hits you dealing {newbossS} damage to your health! you have {newplayerhealth} health left!\n")
                if newplayerhealth<=0:
                    Functions.print_slow("you died!\n")
                    break
        elif choice=="exit":
            Functions.print_slow("you cant exit this battle....\n")
        elif choice=="help":
            Functions.print_slow("The controls are defend-to defend, attack-to attack, inventory-to open inventory, exit-to ......\n")


# import random
# import time
# import math
# import Functions
# from Items import handitemrandom
# from enemies import chosen_enemy
# from Functions import inventory
# from Functions import handslot

# def equipped():
#     return handslot[0] if handslot else None


# game_on = True

# while game_on:
    
#     choice = input("Choose the following; inventory, attack, defend, exit: ")
#     if choice == "inventory":
#         Functions.open_inventory(inventory,handslot)
#     elif choice == "attack":
#         weapon=equipped
#         damage=weapon.strength
#         sum_attack = chosen_enemy.health - weapon.strength
#         print(f"{weapon.strength} damage dealt to {chosen_enemy.type}!")
#     if sum_attack <= 0:
#         print(f"You've killed {chosen_enemy.type}!")
#         break
#     if sum_attack >= 0:
#          print(f"{sum_attack} health of {chosen_enemy.type} left!")
#          print(f"{chosen_enemy.strength} damage dealth to you!")

#     elif choice == "defend":
#         print("Defending")

#     elif choice == "exit":
#         print("You're exiting the battle")
#         break

#     else:
#         print("That wasn't a valid command.")


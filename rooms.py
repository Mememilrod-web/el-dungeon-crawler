# Prototype for now atleast, will be changed later on
from enemies import random_enemy
import random
from Items import random_weapon
from Functions import print_slow
from Battle import battle, bossbattle, player_health, level, chosen_enemy
from enemies import boss_enemy
from Functions import inventory

# import enemies
class weapon:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        
# weapon_list = [weapon("sword"), weapon("axe"), weapon("bow n'quiver"), weapon("shield"), weapon("chainmail armour"), weapon("potion o'harming")]
# chosen_weapon = random.choice(weapon_list)




def show_instructions():
    go = "go [direction(example: north, south, east, west)]"
    get = "get [item]"
    print("---------------------------")
    print("Commands:")
    print(f"To move write '{go}'")
    print(f"To get an item write '{get}'")

def show_status(current_room, rum):
    print("---------------------------")
    if "item" in rum[current_room] and rum[current_room]["item"]:
        print(f"You see a {rum[current_room]['item']}")
    print("---------------------------")

def main(inventory, rum, current_room):
    while True:
        show_status(current_room, rum)
current_room="hall"
rum = {
        "bedroom": {
                    "south": "hall",
                    "enemy": chosen_enemy.type
        },
        "dining room": {
                    "west": "hall",
                    "item": random_weapon().type,
                    "enemy": chosen_enemy.type
        },
        "garden": {
                    "west": "kitchen",
                    "enemy": chosen_enemy.type
                },
        "hall": {
                "south": "kitchen",
                "north": "bedroom",
                "east": "dining room"
                },
        "kitchen": {
                    "north": "hall",
                    "item": random_weapon().type,
                    "enemy": chosen_enemy.type,
                    "east": "garden"
                    }
        }






def elroom(rum,current_room):
    while True:
        show_status(current_room, rum)
        move = input("Enter your move: ").split(" ", 1)

        if move[0] == "help":
            show_instructions()
        elif move[0] == "exit":
            return current_room        # lets the player leave the room loop
        elif len(move) < 2:
            print("Invalid command. Use 'go [direction]' or 'get [item]'.")
        elif move[0] == "go":
            if move[1] in rum[current_room]:
                current_room = rum[current_room][move[1]]
                print("You are now in the", current_room) 
            else:
                print(f"You can't go {move[1]}.")
        elif move[0] == "get":
            if rum[current_room].get("item") == move[1]:
                print_slow(f"You have picked up a {move[1]}\n")
                inventory.append(move[1])
                rum[current_room]["item"] = ""
                print("Your inventory: ", inventory)
            else:
                print(f"You no longer see a {move[1]} in this room.")
        if rum[current_room].get("enemy"):
            print(f"You have encountered a {rum[current_room]['enemy']}! Prepare for battle!")
            battle(chosen_enemy,player_health,level)
            rum[current_room]["enemy"] = ""  # Remove the enemy after the battle
        elif "key" in inventory and current_room == "garden":
            print("You have entered the boss room! prepare for battle!")
            bossbattle(boss_enemy,player_health,level)


# def elroom(inventory, rum, current_room):
#     while True:
#         show_status(current_room, rum)
#         move = input("Enter your move: ").split(" ", 1)

#         if move[0] == "help":
#             show_instructions()
#         elif move[0] == "exit":
#             return current_room
#         elif len(move) < 2:
#             print("Invalid command. Use 'go [direction]' or 'get [item]'.")
#         elif move[0] == "go":
#             if move[1] in rum[current_room]:
#                 current_room = rum[current_room][move[1]]
#                 print("You are now in the", current_room)
#             else:
#                 print(f"You can't go {move[1]}.")
#                 continue
#         elif move[0] == "get":
#             if rum[current_room].get("item") == move[1]:
#                 print_slow(f"You have picked up a {move[1]}\n")
#                 inventory.append(move[1])
#                 rum[current_room]["item"] = ""
#                 print("Your inventory: ", inventory)
#             else:
#                 print(f"You no longer see a {move[1]} in this room.")
#             continue
#         else:
#             print("Unknown command.")
#             continue

#         # Only reached after a successful "go": check what's in the new room
#         if rum[current_room].get("enemy"):
#             print(f"You have encountered a {rum[current_room]['enemy']}! Prepare for battle!")
#             battle(chosen_enemy, player_health, level)
#             rum[current_room]["enemy"] = ""   # remove enemy after the battle

#         if "key" in inventory and current_room == "garden":
#             print("You have entered the boss room! Prepare for battle!")
#             bossbattle(boss_enemy, player_health, level)

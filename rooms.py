# Prototype for now atleast.
import random

class weapon:
    def __init__(self, type):
        self.type = type
        self.strength = (random.randint(1,6))
        
weapon_list = [weapon("sword"), weapon("axe"), weapon("bow n'quiver"), weapon("shield"), weapon("chainmail armour"), weapon("potion o'harming")]
chosen_weapon = random.choice(weapon_list)




def show_instructions():
    go = "go [direction(example: north, south, east, west)]"
    get = "get [item]"
    print("---------------------------")
    print("Commands:")
    print(f"To move write '{go}'")
    print(f"To get an item write '{get}'")

def show_status():
    print("---------------------------")
    if "item" in rum[currentroom] and rum[currentroom]["item"]:
        print(f"You see a {rum[currentroom]['item']}")
    print("---------------------------")

rum = {
        "bedroom": {
                    "south": "hall",
                    "item": chosen_weapon.type
        },
        "dining room": {
                    "west": "hall",
                    "item": chosen_weapon.type
        },
        "garden": {
                    "west": "kitchen",
                    "item": chosen_weapon.type
                },
        "hall": {
                "south": "kitchen",
                "north": "bedroom",
                "east": "dining room"
                },
        "kitchen": {
                    "north": "hall",
                    "item": chosen_weapon.type,
                    "east": "garden"
                    }
        }

currentroom = "hall"
inventory = []




def main(inventory,rum,currentroom):
    while True:
        move = input("Enter your move: ")
        move = move.split(" ", 1)
        if move[0] == "go":
            if move[1] in rum[currentroom]:
                currentroom = rum[currentroom][move[1]]
                print("You are now in the", currentroom)
            else:
                print(f"You can't go {move[1]}.")

        elif move == "help":
            show_instructions()

        elif move == "status":
            show_status()
        
        elif move[0] == "get":
            if move[1] == rum[currentroom]["item"]:
                print(f"You have picked up a {move[1]}")
                inventory.append(move[1])
                rum[currentroom]["item"] = ""
                print("Your inventory: ", inventory)
            else:
                print(f"You no longer see a {move[1]} in this room.")

        elif "key" in inventory and currentroom == "garden":
            print("You have found the key and reached the garden. You win!")
            break
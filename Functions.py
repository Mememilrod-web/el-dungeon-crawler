import time

def print_slow(str): #skapar ett "print_slow" kommand
  for letter in str: #för en bokstav i en string: printa bokstaven med end="" som kontrolerar vad som printas i slutet
    print(letter, end="", flush=True), #flush tvingar buffrad data ut ur memory temporärt
    time.sleep(.05) #en klocka som har en konstant tidsmultiplier
  print 

import time

def print_title(str):
  for letter in str:
    print(letter, end="", flush=True),
    time.sleep(.003)

capacity=5
def inventory(items):
  print(f" -Inventory {inventory}/{capacity}-")
  if len(inventory)==0:
    print_slow("your inventory is currently empty")
  else:
    for i, item in enumerate(inventory, start=1):
      print(f" {i}. {item}")
  print()
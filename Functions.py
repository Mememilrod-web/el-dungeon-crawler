import time

def print_slow(str):
  for letter in str:
    print(letter, end="", flush=True),
    time.sleep(.05)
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
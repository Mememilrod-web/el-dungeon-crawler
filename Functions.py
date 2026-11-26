import time

def print_slow(str):
  for letter in str:
    print(letter, end="", flush=True),
    time.sleep(.1)

import time

def print_title(str):
  for letter in str:
    print(letter, end="", flush=True),
    time.sleep(.003)

def showinventory(items):
  
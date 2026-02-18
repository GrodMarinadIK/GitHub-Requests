import random
from random import randint as rd
# Random float between 0.0 and 1.0
print(f"Random float: {random.random()}")

# Random integer in range (inclusive)
print(f"Random int (1-10): {rd(1, 10)}")

# Choosing from a list
fruits = ["apple", "banana", "cherry", "karawida"]
print(*fruits)
print(f"Random choice: {random.choice(fruits)}")

# Shuffling a list (inplace)
deck = [1, 2, 3, 4, 5]
random.shuffle(deck)
print(f"Shuffled deck: {deck}")
random.shuffle(deck)
print(f"Shuffled deck(2): {deck}")
random.shuffle(deck)
print(f"Shuffled deck(3): {deck}")
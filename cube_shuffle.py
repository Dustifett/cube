#!/usr/bin/env python3

# Import the modules I will need.
import random
import secrets
import argparse
import enum
algorithm = []
faces = ["U", "D", "L", "R", "F", "B"]
# Ask the user how many moves to execute.
num_moves = input("How many moves do you want? ")


# Generate some random moves
random = random.choice(faces)

for faces, in num_moves:
	for face, in faces:
		algorithm += random

print(algorithm)
print(random)
#!/usr/bin/env python3

# Import the modules I will need.
import random
import secrets
import argparse
import enum
algorithm = ""
faces = ["U", "D", "L", "R", "F", "B"]
# Ask the user how many moves to execute.
num_moves = int(input("How many moves do you want? "))
counter = 0


while counter < num_moves:
	for face in faces:
		number_of = random.choice(faces)
	algorithm += number_of
	counter += 1
print(algorithm)
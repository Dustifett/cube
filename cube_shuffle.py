#!/usr/bin/env python3

# Import the needed modules
import random
import sys
import os

# The variables
faces = ["U", "D", "L", "R", "F", "B"]
faces4 = ["U", "D", "L", "R", "F", "B", "Uw", "Dw", "Lw", "Rw", "Fw", "Bw"]
direction = ["", "'", "2"]
cube = ["2x2x2", "3x3x3", "4x4x4"]

# Logic for clearing screen on any os.

def clear_screen():
	# To clear the screen on Windows check the OS name. If "nt" is returned use cls else use clear.
	if os.name == "nt":
		os.system("cls")
	else:
		os.system("clear")

# Ask the user what size cube they are using.
def size():
	puzzle = input(f"Type the number of your cube from below: \n1 {cube[0]}\n2 {cube[1]}\n3 {cube[2]}\n")
	my_cube = ""
	for x in puzzle:
		if x == "1":
			print("\n" + "=" * 22 + "\n" + f"You selected {cube[0]}.")
			my_cube = cube[0]
		elif x == "2":
			print("\n" + "=" * 22 + "\n" + f"You selected {cube[1]}.")
			my_cube = cube[1]
		elif x == "3":
			print("\n" + "=" * 22 + "\n" + f"You selected {cube[2]}.")
			my_cube = cube[2]			
		else:
			sys.exit("Sorry, that isn't supported!\nPlease make a selection from the list above.")
	return my_cube

# Determine how many moves are needed to shuffle, based off size of cube.
def num_moves(my_cube):
	# Get the number of moves to be generated
	moves = 0
	if my_cube == "4x4x4":
		moves = 45
	elif my_cube == "3x3x3":
		moves = 35
	elif my_cube == "2x2x2":
		moves = 25
	return moves

def scramble(moves, faces, my_cube):
	algorithm = []
	while moves > 0:
		if my_cube == "4x4x4":
			algorithm.append(random.choice(faces4) + random.choice(direction))
		else:
			algorithm.append(random.choice(faces) + random.choice(direction))
		moves -= 1
	return " ".join(algorithm)

def main():
	my_cube = size()
	clear_screen()
	moves = num_moves(my_cube)
	algorithm = scramble(moves, faces, my_cube)
	print("=" * 22 + "\n" + "Here's your algorithm:" + "\n" + "=" * 22 + (f"\n{algorithm}"))

main()

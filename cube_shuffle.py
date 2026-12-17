#!/usr/bin/env python3

# Import the modules I will need.
import random
import re

faces = ["U", "D", "L", "R", "F", "B"]
direction = ["", "'", "2"]
my_cube = ""
cube = ["2x2x2", "3x3x3", "4x4x4"]
moves = 0
# algorithm = ""
def size():
	# Get the type of cube
	puzzle = input(f"Type the number of your cube from below: \n1 {cube[0]}\n2 {cube[1]}\n3 {cube[2]}\n")
	for x in puzzle:
		if x == "1":
			print(f"You selected {cube[0]}.")
			my_cube = cube[0]
		elif x == "2":
			print(f"You selected {cube[1]}.")
			my_cube = cube[1]
		elif x == "3":
			print(f"You selected {cube[2]}.")
			my_cube = cube[2]			
		else:
			None
	return my_cube

def num_moves(my_cube):
	# Get the number of moves to be generated
	if my_cube == "4x4x4":
		moves = 40
	else:
		moves = 20
	return moves

def scramble(moves, faces):
	algorithm = ""
	while moves > 0:
		algorithm += random.choice(faces)
		algorithm += random.choice(direction)
		new_rithm = re.sub(r"[A-Z]*", "r ", algorithm)
		moves -= 1
	return algorithm
	return new_rithm

result = scramble(moves, faces)
print("Here is the test {}".format(result))

def main():
	my_cube = size()
	moves = num_moves(my_cube)
	algorithm = scramble(moves, faces)
	print(f"Here's your algorithm:\n{algorithm}")
	print(new_rithm)


main()
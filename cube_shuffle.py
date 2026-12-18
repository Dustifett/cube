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
axes = {"U":"UD", "D":"UD","L":"RL", "R":"RL", "F":"FB", "B":"FB"}

# Logic for clearing screen on any os.
def clear_screen():
	# To clear the screen on Windows check the OS name. If "nt" is returned use cls else use clear.
	if os.name == "nt":
		os.system("cls")
	else:
		os.system("clear")

# Logic for returning axis group for the face.
def axis_of(faces):
	return axes[faces[0]]

# Determine what moves are allowed without redundancy.
def valid_next_faces(faces, last_face, prev_face):
	candidates = []
	for f in faces:
		candidates.append(f)
	# Rule 1: can't repeat the last face.
	filtered_candidates = []
	for f in candidates:
		if f != last_face:
			filtered_candidates.append(f)
	candidates = filtered_candidates
	# Rule 2: If last two faces share an axis, the next must be a different axis.
	if prev_face and axis_of(last_face) == axis_of(prev_face):
		bad_axis = axis_of(last_face)
		filtered_candidates2 = []
		for f in candidates:
			if axis_of(f) != bad_axis:
				filtered_candidates2.append(f)
		candidates = filtered_candidates2
	return candidates

# Ask the user what size cube they are using.
def size():
	puzzle = input(f"Please tell me what cube you have.\n\n1 Never mind, exit this script.\n2 I have a {cube[0]}.\n3 I have a {cube[1]}.\n4 I have a {cube[2]}.\n")
	my_cube = ""
	for x in puzzle:
		if x == "1":
			sys.exit("Sorry to see you go so soon. Was it something I said?")
		elif x == "2":
			print("\n" + "=" * 28 + "\n" + f"You selected {cube[0]}.")
			my_cube = cube[0]
		elif x == "3":
			print("\n" + "=" * 28 + "\n" + f"You selected {cube[1]}.")
			my_cube = cube[1]
		elif x == "4":
			print("\n" + "=" * 28 + "\n" + f"You selected {cube[2]}.")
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
	last_face = []
	prev_face = []
	if my_cube != "4x4x4":
		while moves > 0:
			if algorithm:
				last_face = algorithm[-1][0]
			else:
				None
			if len(algorithm) >= 2:
				prev_face = algorithm[-2][0]
			else:
				None
			pool = valid_next_faces(faces, last_face, prev_face)
			face = random.choice(pool)
			dir = random.choice(direction)
			algorithm.append(face + dir)
			moves -= 1
	elif my_cube == "4x4x4":
		while moves > 0:
			if algorithm:
				last_face = algorithm[-1][0]
			else:
				None
			if len(algorithm) >= 2:
				prev_face = algorithm[-2][0]
			else:
				None
			pool = valid_next_faces(faces4, last_face, prev_face)
			face = random.choice(pool)
			dir = random.choice(direction)
			algorithm.append(face + dir)
			moves -= 1
	return " ".join(algorithm)

def main():
	my_cube = size()
	clear_screen()
	moves = num_moves(my_cube)
	algorithm = scramble(moves, faces, my_cube)
	print("=" * 28 + "\n" + f"Here's your algorithm: {my_cube}" + "\n" + "=" * 28 + (f"\n{algorithm}"))

main()

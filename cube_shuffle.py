#!/usr/bin/env python3

# Import the needed modules
import random
import sys
import os

# The variables
faces = ["U", "D", "L", "R", "F", "B"]
faces_4 = ["U", "D", "L", "R", "F", "B", "Uw", "Dw", "Lw", "Rw", "Fw", "Bw"]
direction = ["", "'", "2"]
cube = ["2x2x2", "3x3x3", "4x4x4"]
axes = {"U":["U", "D"], "D":["D", "U"],"L":["L", "R"], "R":["R", "L"], "F":["F", "B"], "B":["B", "F"]}
axes_4 = {"U":["U", "Uw", "D", "Dw"], "D":["D", "Dw", "U", "Uw"], "L":["L", "Lw", "R", "Rw"], "R":["R", "Rw", "L", "Lw"], "F":["F", "Fw", "B", "Bw"], "B":["B", "Bw", "F", "Fw"], "Uw":["Uw", "U", "Dw", "D"], "Dw":["Dw", "D", "Uw", "U"], "Lw":["Lw", "L", "Rw", "R"], "Rw":["Rw", "R", "Lw", "L"], "Fw":["Fw", "F", "Bw", "B"], "Bw":["Bw", "B", "Fw", "F"]}
face_families = {"U": ["U", "Uw"], "Uw": ["U", "Uw"],"D": ["D", "Dw"], "Dw": ["D", "Dw"], "L": ["L", "Lw"], "Lw": ["L", "Lw"],"R": ["R", "Rw"], "Rw": ["R", "Rw"],"F": ["F", "Fw"], "Fw": ["F", "Fw"],"B": ["B", "Bw"], "Bw": ["B", "Bw"]}

# Ask the user what size cube they are using.
def size():
	puzzle = input(f"Please tell me what cube you have.\n\n1 Never mind, exit this script.\n2 I have a {cube[0]}.\n3 I have a {cube[1]}.\n4 I have a {cube[2]}.\n")
	my_cube = ""
	if puzzle == "1":
			sys.exit("Sorry to see you go so soon. Was it something I said?")
	elif puzzle == "2":
		my_cube = cube[0]
	elif puzzle == "3":
		my_cube = cube[1]
	elif puzzle == "4":
		my_cube = cube[2]			
	else:
		sys.exit("Sorry, that isn't supported!\nPlease make a selection from the list above.")
	return my_cube

# Logic for clearing screen on any os.
def clear_screen():
	# To clear the screen on Windows check the OS name. If "nt" is returned use cls else use clear.
	if os.name == "nt":
		os.system("cls")
	else:
		os.system("clear")

# Logic for returning axis group for the face.
def axis_of(face, my_cube):
	if my_cube == "4x4x4":
		return axes_4[face]
	return axes[face]

# Identify the face relation without relying on notation
def get_face_family(face, my_cube):
	if my_cube == "4x4x4":
		return face_families[face]
	return face

# Determine what moves are allowed without redundancy.
def valid_next_faces(faces, last_face, prev_face, my_cube):
	candidates = faces.copy()
	
	# Rule 1: can't repeat the last face family.
	filtered_candidates = []
	if last_face:
		last_family = get_face_family(last_face, my_cube)
		for f in candidates:
			if get_face_family(f, my_cube) != last_family:
				filtered_candidates.append(f)
		candidates = filtered_candidates

	# Rule 2: Don't repeat face families within three consecutive moves.
	filtered_candidates2 = []
	if prev_face:
		prev_family = get_face_family(prev_face, my_cube)
		for f in candidates:
			if get_face_family(f, my_cube) != prev_family:
				filtered_candidates2.append(f)
		candidates = filtered_candidates2


	# Rule 3: If last two faces share an axis, the next must be a different axis.
	bad_axis = None
	if prev_face and last_face:
		if axis_of(last_face, my_cube) == axis_of(prev_face, my_cube):
			bad_axis = axis_of(last_face, my_cube)
			filtered_candidates3 = []
			for f in candidates:
				if axis_of(f, my_cube) != bad_axis:
					filtered_candidates3.append(f)
			candidates = filtered_candidates3
	return candidates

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
	last_face = None
	prev_face = None
	if my_cube == "4x4x4":
		faces = faces_4
	while moves > 0:
		if len(algorithm) >= 2:
			prev_face = algorithm[-2][0:-1] if algorithm[-2].endswith(("'", "2")) else algorithm[-2]
		else:
			prev_face = None
		if algorithm:
			last_face = algorithm[-1][0:-1] if algorithm[-1].endswith(("'", "2")) else algorithm[-1]
		else:
			last_face = None
		pool = valid_next_faces(faces, last_face, prev_face, my_cube)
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

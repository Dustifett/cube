I can use the following built in modules:
	* random - to pick random faces U,D,L,R,F,B and random move modifiers ', 2, or none using random.choice().
	* secrets - for cryptographically strong randomness for scrambles
	* argparse - useful for passing args like --length 20 or puzzle size 3x3 or 4x4
	* enum - Helpful for cleanly defining cube faces, axes X, Y, Z and colors without relying on messy magic strings or numbers.
Scramble logic tip
	* Prevent consecutive identical faces: Do not allow R immediately followed by R' or R2.
	* Prevent redundant parallel moves: Avoid three consecutive moves on the same axis such as RLR, since R and L do not affect each other and can be combined.

2x2x2 = 20 moves
3x3x3 = 20 moves based off WCA rules
4x4x4 = 40 moves based off WCA rules
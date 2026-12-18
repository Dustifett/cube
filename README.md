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

There are two standard rules used by WCA-style scramblers:

| Rule | Banned pattern | Why |
|---|---|---|
| **No same-face repeat** | `R R`, `R R'`, `R R2` | Collapses to a single turn (or nothing) |
| **No same-axis return** | `R L R`, `U D U'`, `F B F2` | Opposite faces commute, so it collapses to a shorter sequence |

Here's how to implement both in your `scramble()`:

```python
import random

# Axis groups: faces that share the same rotation axis
AXES = {
    "U": "UD", "D": "UD",
    "L": "RL", "R": "RL",
    "F": "FB", "B": "FB",
}

def axis_of(face):
    """Return the axis group for a face (handles wide moves like 'Rw')."""
    return AXES[face[0]]

def valid_next_faces(faces, last_face, prev_face):
    """Filter out faces that would create a redundant sequence."""
    candidates = list(faces)
    # Rule 1: can't repeat the last face
    candidates = [f for f in candidates if f != last_face]
    # Rule 2: if last two faces share an axis, the next must be a different axis
    if prev_face and axis_of(last_face) == axis_of(prev_face):
        bad_axis = axis_of(last_face)
        candidates = [f for f in candidates if axis_of(f) != bad_axis]
    return candidates

def scramble(moves, faces, my_cube):
    tokens = []
    for _ in range(moves):
        last_face = tokens[-1][0] if tokens else None
        prev_face = tokens[-2][0] if len(tokens) >= 2 else None

        pool = valid_next_faces(faces, last_face, prev_face)
        face = random.choice(pool)
        direction = random.choice(["", "'", "2"])
        tokens.append(face + direction)

    return " ".join(tokens)
```

**How it works:**

- **Rule 1** — `f != last_face` eliminates any face (or wide face) that matches the previous token. So after `R`, you can't pick `R`, `Rw`, etc.
- **Rule 2** — if the last two faces are on the same axis (e.g. `R` then `L`), the next pick is restricted to the *other two* axes. This blocks `R L R`.

**Note for 4x4x4:** since `faces4` includes both `R` and `Rw` on the same axis, the `axis_of()` helper strips the `w` suffix so they're treated as the same axis. You may also want to decide whether `R` followed by `Rw` should be blocked (it's on the same axis, so Rule 2 would handle it if `Rw` came two moves back). If you want to treat `R` and `Rw` as the *same face* for Rule 1, tighten the comparison:

```python
def face_key(face):
    """Treat R and Rw as the same face."""
    return face.replace("w", "")

# Rule 1 becomes:
candidates = [f for f in candidates if face_key(f) != face_key(last_face)]
```

This way `R` → `Rw` and `Rw` → `R` are both blocked, which is what most 4x4 scramblers do.


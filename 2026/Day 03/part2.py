import os
from time import time
SCRIPT_PATH = os.path.abspath(os.path.dirname(__file__))

############################################################
# Main solution code here

def solve(lines):
    result = 0
    w = len(lines[0])
    h = len(lines)
    # Four pointers: ly, ry and lx, rx
    for ly in range(h):
        for lx in range(w):
            # (lx, ly) is the top most corner of the square
            # (rx, ry) is the next corner, with rx > lx and ry >= ly
            # Early-out
            if lines[ly][lx] == ".": continue
            for ry in range(ly, h):
                for rx in range(lx + 1, w):
                    # Early-out
                    if lines[ry][rx] == ".": continue

                    sx = rx - lx # Note that this becomes the y offset for the next corner
                    sy = ry - ly # Likewise this becomes the x offset

                    # (lx, ly) + (sx, sy) = (rx, ry)
                    # Next point: (rx, ry) + (-sy, sx) = px, py
                    # Next point: (px, py) + (-sx, -sy) = qx, qy

                    px = rx - sy
                    py = ry + sx

                    # Not enough space below
                    if py >= h: continue

                    qx = px - sx
                    qy = py - sy

                    # Not enough space to the left
                    if qx < 0: continue

                    # Check for square
                    if lines[py][px] == ".": continue
                    if lines[qy][qx] == ".": continue

                    result += 1
    
    return result


############################################################
# Boilerplate

with open(os.path.join(SCRIPT_PATH, "sample.txt")) as f:
    sample = [line.strip() for line in f.readlines()]

with open(os.path.join(SCRIPT_PATH, "input.txt")) as f:
    puzzle = [line.strip() for line in f.readlines()]

UNITS = ["s", "ms", "μs"]

SAMPLE_START = time()
sample_result = solve(sample)
time_taken = time() - SAMPLE_START

unit_idx = 0
while time_taken < 1 and unit_idx < len(UNITS) - 1:
    time_taken *= 1000
    unit_idx += 1

print("Sample:")
print(f"Time: {time_taken:.2f}{UNITS[unit_idx]}")
print(f"Result: {sample_result}")
print()

PUZZLE_START = time()
puzzle_result = solve(puzzle)
time_taken = time() - PUZZLE_START

unit_idx = 0
while time_taken < 1 and unit_idx < len(UNITS) - 1:
    time_taken *= 1000
    unit_idx += 1

print("Puzzle:")
print(f"Time: {time_taken:.2f}{UNITS[unit_idx]}")
print(f"Result: {puzzle_result}")

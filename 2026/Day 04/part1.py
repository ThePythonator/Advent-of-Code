import os
from time import time
SCRIPT_PATH = os.path.abspath(os.path.dirname(__file__))

############################################################
# Main solution code here

def get_barcode_cost(barcode):
    length = 0
    valid = False
    # Try each length, starting with the smallest possible
    while not valid:
        length += 1
        valid = True
        # Check every position modulo length
        for i in range(length):
            chars = set()
            idx = i
            # Check every case where idx % length == i
            # They must be the same character or wildcards
            while idx < len(barcode):
                if barcode[idx] != "?":
                    chars.add(barcode[idx])
                    if len(chars) > 1: break
                idx += length

            if len(chars) > 1:
                valid = False
                break
    return length

def solve(lines):
    result = 0
    for barcode in lines:
        result += get_barcode_cost(barcode)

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

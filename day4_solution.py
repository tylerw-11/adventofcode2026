import sys
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{4}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Finds the fewest number of instructions for a list of characters
def check(i: int, chars: list[str | None]) -> bool:
    rest: list[str | None] = [None] * len(chars)
    for pos, char in enumerate(chars):
        if char:
            new_pos = pos % i
            if rest[new_pos] and rest[new_pos] != char: return False
            else: rest[new_pos] = char
    return True

# Find the total number of required instrutions
def part1(data: str) -> int:
    lines = data.splitlines()

    total = 0
    for line in lines:
        chars = [char if char != "?" else None for char in line]
        i = 1
        while not check(i, chars):
            i += 1
        total += i

    return total

# Find the fewest number of instructions
def part2(data: str) -> int:
    chars = [char if char != "?" else None for char in "".join(data.splitlines())]
    i = 1
    while not check(i, chars):
        i += 1
    
    return i

wrap_all_functions(__name__)

# Collects the input data and runs the solution
if __name__ == "__main__":
    debug = "-v" in sys.argv
    
    print(f"Called {sys.argv[0]}", end="")
    if debug: print(f" in debugging mode\n")
    else: print("\n")

    data: str = collect_input() # pyright: ignore[reportAssignmentType]

    sol1, sol2 = part1(data), part2(data)

    if sol1: print("Part 1:", sol1)
    if sol2: print("Part 2:", sol2)

import sys, math
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{8}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Gets the parameters
def get_param(data: str) -> dict:
    param = dict()
    lines = data.splitlines()
    for line in lines:
        key, value = line.split(": ")
        if value.isnumeric(): value = int(value)
        param[key] = value
    return param

# Generates the password for given parameters
def gen_pass(seed: str, start: int, length: int) -> str:
    n = len(seed)
    res = []

    for target_idx in range(start - 1, start - 1 + length):
        idx = target_idx
        while idx >= n:
            i = (math.isqrt(1 + 8 * (idx - n)) - 1) // 2

            prev_len = n + i * (i + 1) // 2
            offset = idx - prev_len

            idx = 2 * i - offset

        res.append(seed[idx])

    return "".join(res)

# Generates the password for the challenge parameters
def part1(data: str) -> str:
    param = get_param(data)
    return gen_pass(param["Seed"], param["Password start"], param["Password length"])

# Generates the password for the modified parameters
def part2(data: str) -> str:
    param = get_param(data)
    return gen_pass(param["Seed"], param["Password start"] + 100000000000000, param["Password length"])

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

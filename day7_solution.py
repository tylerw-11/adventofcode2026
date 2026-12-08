import sys, re
from exception_wrapper import wrap_all_functions
from z3 import And, Bool, Real, Solver, sat

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{7}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Finds the coordinates of all points
# AI generated because my solution (using constraints) was very, very slow
def solve(insts: list[str]) -> dict[str, tuple[int, int]]:
    if isinstance(insts, str):
        insts = insts.splitlines()

    solver = Solver()
    coords = {}

    def get_pt(name: str):
        name = name.strip()
        if name not in coords:
            coords[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
        return coords[name]

    for idx, line in enumerate(insts):
        line = line.strip()
        if not line:
            continue

        tag = Bool(f"Line {idx + 1}: {line}")

        # Inside your loop:
        if m := re.fullmatch(r"(.+?) is at ([+-]?\d+),([+-]?\d+)", line):
            px, py = get_pt(m.group(1))
            solver.assert_and_track(
                And(px == int(m.group(2)), py == int(m.group(3))), tag
            )

        elif m := re.fullmatch(r"(.+?) is ([+-]?\d+),([+-]?\d+) from (.+)", line):
            ax, ay = get_pt(m.group(1))
            dx, dy = int(m.group(2)), int(m.group(3))
            bx, by = get_pt(m.group(4))
            solver.assert_and_track(And(ax == bx + dx, ay == by + dy), tag)

        elif m := re.fullmatch(r"(.+?) is between (.+?) and (.+)", line):
            ax, ay = get_pt(m.group(1))
            bx, by = get_pt(m.group(2))
            cx, cy = get_pt(m.group(3))
            solver.assert_and_track(And(2 * ax == bx + cx, 2 * ay == by + cy), tag)

    result = solver.check()
    if result != sat:
        print("CONFLICTING RULES:")
        for item in solver.unsat_core():
            print(" ->", item)
        return {}

    model = solver.model()
    result = {}
    for p, (x, y) in coords.items():
        # Convert Z3 RatNumRef (rational fraction) to float or int
        fx = float(model[x].as_fraction())
        fy = float(model[y].as_fraction())
        result[p] = (int(fx) if fx.is_integer() else fx,
                    int(fy) if fy.is_integer() else fy)

    return result

# Finds the location of the shovel
def part1(data: str) -> tuple[int, int]:
    solution = solve(data.splitlines())
    return solution["SHOVEL"]

# Finds the location of the giant X
def part2(data: str) -> tuple[int, int]:
    solution = solve(data.splitlines())
    return solution["X"]

#wrap_all_functions(__name__)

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

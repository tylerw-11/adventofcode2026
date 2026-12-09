import sys
from exception_wrapper import wrap_all_functions
from get_input_data import get_input_from_url
from ortools.sat.python import cp_model

# Collects input data
def collect_input(DAY: int) -> str | None:
    FILE = get_input_from_url(DAY, debug)

    try:
        with open(FILE, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Constructs the mainboard grid
def construct_grid(data: str, val: dict[str, tuple]) -> list[list[tuple]]:
    lines = data.strip().splitlines()
    new_width = len(lines[0]) + 2
    pad = [val["#"]]

    middle = [pad + [val[x] for x in line] + pad for line in lines]
    return [pad * new_width] + middle + [pad * new_width]

# Finds the partial fix for the board
def partial_fix(grid: list[list[tuple]]) -> list[list[tuple]]:
    rows = len(grid)
    cols = len(grid[0])
    
    complete = False
    progress = True
    while progress and not complete:
        complete = True
        progress = False  # Safety check to prevent infinite loops
    
        for i in range(1, rows - 1):
            for j in range(1, cols - 1):
                # Only modify damaged traces
                if 0 in grid[i][j]:
                    # Propagate constraints from neighbors
                    neighbors = [
                        grid[i-1][j][1],  # UP's down
                        grid[i+1][j][0],  # DOWN's up
                        grid[i][j-1][3],  # LEFT's right
                        grid[i][j+1][2]   # RIGHT's left
                    ]
    
                    new = list(grid[i][j])
                    for idx, new_val in enumerate(neighbors):
                        if new_val != 0:
                            new[idx] = new_val
    
                    # Deduce remaining directions (every pipe has two 1s and two -1s)
                    if new.count(1) == 2:
                        new = [-1 if x == 0 else x for x in new]
                    elif new.count(-1) == 2:
                        new = [1 if x == 0 else x for x in new]
    
                    new_tuple = tuple(new)
                    if new_tuple != grid[i][j]:
                        grid[i][j] = new_tuple
                        progress = True
    
                    if 0 in grid[i][j]:
                        complete = False
    return grid

# Finds the fix of the mainboard that follows a Hamiltonian cycle
# AI generated; you can probably see why I didn't complete this myself
def fix(grid: list[list[tuple]]) -> list[list[tuple]]:
    grid = partial_fix(grid)
    rows, cols = len(grid), len(grid[0])

    # The non-wall cells are the vertices
    # A selected directed circuit arc represents a pipe connection
    # AddCircuit requires one cycle through all vertices
    # The paired-arc constraint prevents using an edge twice
    positions = [
        (r, c)
        for r in range(1, rows - 1)
        for c in range(1, cols - 1)
        if grid[r][c] != (-1, -1, -1, -1)
    ]

    node_at = {pos: node for node, pos in enumerate(positions)}
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    model = cp_model.CpModel()
    arcs = []
    edge_arcs = {}

    for (r, c), node in node_at.items():
        for dr, dc in directions:
            neighbor = (r + dr, c + dc)
            if neighbor not in node_at:
                continue
            other = node_at[neighbor]
            arc = model.NewBoolVar(f"arc_{node}_{other}")
            arcs.append((node, other, arc))
            edge_arcs.setdefault(frozenset((node, other)), []).append(arc)

    for paired_arcs in edge_arcs.values():
        model.AddAtMostOne(paired_arcs)

    model.AddCircuit(arcs)

    # Enforce all connections already known after local propagation
    for (r, c), node in node_at.items():
        for side, (dr, dc) in enumerate(directions):
            neighbor = (r + dr, c + dc)
            paired_arcs = (
                edge_arcs.get(frozenset((node, node_at[neighbor])))
                if neighbor in node_at
                else None
            )
            current = grid[r][c][side]
            if current == 1:
                model.Add(sum(paired_arcs) == 1)
            elif current == -1 and paired_arcs:
                model.Add(sum(paired_arcs) == 0)

    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 8

    # Convert each chosen connection back into the tile's (UP, DOWN, LEFT, RIGHT) tuple representation
    # Keep the padded wall border intact
    solved = [row[:] for row in grid]
    for (r, c), node in node_at.items():
        sides = []
        for dr, dc in directions:
            neighbor = (r + dr, c + dc)
            if neighbor not in node_at:
                sides.append(-1)
                continue
            other = node_at[neighbor]
            chosen = any(
                solver.Value(arc)
                for arc in edge_arcs[frozenset((node, other))]
            )
            sides.append(1 if chosen else -1)
        solved[r][c] = tuple(sides)

    return solved

# Calculates the time to print the partially fixed board
def part1(data: str) -> int:
    # (UP, DOWN, LEFT, RIGHT)
    # -1 -> NOT POSSIBLE
    # 0 -> POSSIBLE
    # 1 -> REQUIRED
    val = {
        "#": (-1, -1, -1, -1),
        ".": (0, 0, 0, 0),
        "|": (1, 1, -1, -1),
        "-": (-1, -1, 1, 1),
        "F": (-1, 1, -1, 1),
        "7": (-1, 1, 1, -1),
        "L": (1, -1, -1, 1),
        "J": (1, -1, 1, -1)
    }

    grid = construct_grid(data, val)
    grid = partial_fix(grid)

    cost = {
        "#": 0,
        ".": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }

    total = 0
    val_lookup = {v: k for k, v in val.items()}
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):
            key = val_lookup.get(grid[i][j])
            if key: total += cost[key] * (1 + (i - 1) + 1000 * (j - 1))

    return total

# Calculates the time to print the partially fixed board
def part2(data: str) -> int:
    # (UP, DOWN, LEFT, RIGHT)
    # -1 -> NOT POSSIBLE
    # 0 -> POSSIBLE
    # 1 -> REQUIRED
    val = {
        "#": (-1, -1, -1, -1),
        ".": (0, 0, 0, 0),
        "|": (1, 1, -1, -1),
        "-": (-1, -1, 1, 1),
        "F": (-1, 1, -1, 1),
        "7": (-1, 1, 1, -1),
        "L": (1, -1, -1, 1),
        "J": (1, -1, 1, -1)
    }
    
    grid = construct_grid(data, val)
    grid = fix(grid)

    cost = {
        "#": 0,
        ".": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }
    
    total = 0
    val_lookup = {v: k for k, v in val.items()}
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):
            key = val_lookup.get(grid[i][j])
            if key: total += cost[key] * (1 + (i - 1) + 1000 * (j - 1))
    
    return total

wrap_all_functions(__name__)

# Collects the input data and runs the solution
if __name__ == "__main__":
    debug = "-v" in sys.argv
    DAY = int(sys.argv[0][3])
    
    print(f"Called {sys.argv[0]}", end="")
    if debug: print(f" in debugging mode\n")
    else: print("\n")

    data = collect_input(DAY)

    sol1, sol2 = part1(data), part2(data) # pyright: ignore[reportArgumentType]

    if sol1: print("Part 1:", sol1)
    if sol2: print("Part 2:", sol2)

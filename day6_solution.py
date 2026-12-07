import sys, copy, numpy as np
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{6}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Stores the connections
def list_connections(data: str) -> dict[int, set[int]]:
    insts = data.splitlines()
    connections: dict[int, set[int]] = dict()
    for inst in insts:
        left, right = inst.split("-", 1)
        i = int(left)
        cons = [int(x) for x in right.split(",")]
        if i not in connections: connections[i] = set()
        for j in cons:
            if j not in connections: connections[j] = set()
            connections[i].add(j)
            connections[j].add(i)
    return connections

# Finds the middle of the grid
def part1(data: str) -> int:
    connections = list_connections(data)

    # Using onion peel method to strip away outer nodes repeatedly until there is only one node left
    filtered_cons = connections.copy()
    while len(filtered_cons) > 1:
        cons_copy = copy.deepcopy(filtered_cons)
        for node, cons in filtered_cons.items():
            if len(cons) < 4 and node in cons_copy:
                cons_copy.pop(node)
                for con in cons:
                    if con in cons_copy: cons_copy[con].remove(node)
        filtered_cons = cons_copy
    centre, _ = filtered_cons.popitem()
    return centre

# Finds the coordinates of ID 2026
# AI generated because the solution is too complicated to be worth implementing
def part2(data: str):
    connections = list_connections(data)
    
    # 1. Build Row 0 by walking along the outer edge from one corner to the next
    start = next(x for x, cons in connections.items() if len(cons) == 2)
    first_row = [start, next(iter(connections[start]))]
    while len(connections[first_row[-1]]) > 2:
        first_row.append(next(x for x in connections[first_row[-1]] if len(connections[x]) < 4 and x != first_row[-2]))

    # 2. Fill remaining rows: each node has only 1 unvisited neighbor (directly below it)
    grid = [first_row]
    visited = set(first_row)
    while len(visited) < len(connections):
        next_row = [next(x for x in connections[node] if x not in visited) for node in grid[-1]]
        grid.append(next_row)
        visited.update(next_row)

    # Map every node -> (row, col)
    node_map = {node: (x, y) for x, row in enumerate(grid) for y, node in enumerate(row)}

    # 3. Solve affine transform from (r, c) -> (x, y) using the 3 known points
    known = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    A = np.array([[*node_map[n], 1] for n in known])
    B = np.array([xy for xy in known.values()])
    M = np.linalg.solve(A, B)

    r, c = node_map[2026]
    x, y = np.round([r, c, 1] @ M).astype(int)
    return int(x), int(y)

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

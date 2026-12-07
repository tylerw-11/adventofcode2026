import sys
from exception_wrapper import wrap_all_functions

# Collects input data
def collect_input() -> str | None:
    # FILL IN DAY
    file_path = f"input/day{5}_input.txt"

    try:
        with open(file_path, "r") as f: data = f.read().strip()
    except FileNotFoundError as e:
        if debug: raise e
        return None
    return data

# Turns a nested list into a 1D list while keeping all items
def flatten(items: list[list]) -> list:
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

# Returns the sum of every distinct reachable number in 3 instructions
def part1(data: str) -> int:
    def reachable_numbers(inst_list: list[str], n: int, i: int) -> list:
        nums = [n]
        
        for inst in inst_list:
            if inst[0] in "1 2 3 4 5 6 7 8 9 0".split():
                if len(inst) > 1 and inst[1:3] == "->":
                    num = [x for x in str(n)]
                    for p, x in enumerate(num):
                        if x == inst[0]: num[p] = inst[3]
                    num = int("".join(num))
                else:
                    num = n * 10 + int(inst[0])
            elif inst[0] in "*/":
                if inst[0] == "*":
                    num = n * int(inst[1])
                elif inst[0] == "/":
                    num = n // int(inst[1])
            elif inst == "oct":
                num = int(format(n, 'o'))
            elif inst == "bksp":
                num = n // 10
            else:
                continue
            nums.append(num)

        if i <= 0: return nums
        else: return [reachable_numbers(inst_list, num, i-1) for num in nums]

    inst_list = [inst[1:-1] for inst in data.split()]
    nums = set(flatten(reachable_numbers(inst_list, 0, 2)))
    return sum(nums)

# Finds all reachable numbers from an instruction set within an upper bound
def part2(data: str) -> int:
    def reachable_numbers(inst_list: list[str], n: int) -> list[int]:
        nums = [n]
    
        for inst in inst_list:
            if inst[0] in "1 2 3 4 5 6 7 8 9 0".split():
                if len(inst) > 1 and inst[1:3] == "->":
                    num = [x for x in str(n)]
                    for p, x in enumerate(num):
                        if x == inst[0]: num[p] = inst[3]
                    num = int("".join(num))
                else:
                    num = n * 10 + int(inst[0])
            elif inst[0] in "*/":
                if inst[0] == "*":
                    num = n * int(inst[1])
                elif inst[0] == "/":
                    num = n // int(inst[1])
            elif inst == "oct":
                num = int(format(n, 'o'))
            elif inst == "bksp":
                num = n // 10
            else:
                continue
            nums.append(num)

        filtered_nums = []
        for pos, num in enumerate(nums):
            if num < 10000: filtered_nums.append(num)
        return filtered_nums
    
    inst_list = [inst[1:-1] for inst in data.split()]
    nums = set()
    new_nums = set([0])
    while nums != new_nums:
        nums = new_nums.copy()
        reached_nums = set()
        for n in new_nums:
            reach = set(reachable_numbers(inst_list, n))
            for x in reach:
                reached_nums.add(x)
        for x in reached_nums:
            new_nums.add(x)
    return sum(new_nums)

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

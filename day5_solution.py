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

# Returns the sum of every distinct reachable number in 3 instructions
def part1(data: str) -> int:
    def reachable_numbers(inst_list: list[str], n: int, i: int) -> list:
        nums: set[int] = set()
        for inst in inst_list:
            if inst[0] in "1234567890":
                if inst[1:2] == "->":
                    nums.add(int("".join([str(char) if char != inst[0] else inst[3] for char in str(n)])))
                else:
                    nums.add(n * 10 + int(inst[0]))
            elif inst[0] in "*/":
                if inst[0] == "*":
                    nums.add(n * int(inst[1]))
                elif inst[0] == "/":
                    nums.add(n // int(inst[1]))
            elif inst == "oct":
                nums.add(int(format(n, 'o')))
            elif inst == "bksp":
                nums.add(n % 10)
        if i <= 0: return list(nums)
        else:
            return [reachable_numbers(inst_list, num, i-1) for num in nums]

    def flatten(items: list[list]) -> list:
        result = []
        for item in items:
            if isinstance(item, list):
                result.extend(flatten(item))
            else:
                result.append(item)
        return result

    inst_list = [inst[1:-1] for inst in data.split()]
    nums = set(flatten(reachable_numbers(inst_list, 0, 3)))
    return sum(nums)

# Part 2 solution
def part2(data: str):
    return None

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

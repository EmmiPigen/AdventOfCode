import sys
from pathlib import Path
from time import time

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def ConvertOct(input):
    if input == 0:
        return (input)
    decimal = int(input)
    return int(oct(decimal)[2:])


def bksp(input):
    i = str(input)
    # print(i)
    if len(i) == 1:
        return 0

    if len(i) > 1:
        i = i[:-1]
        return int(i)


def replaceIns(input, x, y):
    i = str(input)
    return int(i.replace(x, y))


def addIns(input, x):
    i = str(input)
    return i + x


def mult(input, x):
    i = int(input)
    return i * int(x)


def divd(input, x):
    i = int(input)
    return int(i / int(x))


def runInst(raw_inst: str, val):
    # print("Running instruction:", raw_inst, "on value:", val)
    if "bksp" in raw_inst:
        return bksp(val)
    elif "oct" in raw_inst:
        return ConvertOct(val)
    elif "->" in raw_inst:
        a, b = raw_inst.split("->")
        return replaceIns(val, a, b)
    elif "/" in raw_inst:
        return divd(val, raw_inst.strip("/"))
    elif "*" in raw_inst:
        return mult(val, raw_inst.strip("*"))
    else:
        return addIns(val, raw_inst)


def dfs(instructions: list[str], max_depth):
    visited = set()
    start = (0, 0)
    visited.add(start)
    stack = [start]

    while stack:
        val, clicks = stack.pop()
        if clicks == max_depth:
            continue

        for instruction in instructions:
            inst = instruction.strip("[]")
            new_input = runInst(inst, val)
            # print("   New input:", new_input, "from instruction:", inst)
            new_clicks = clicks + 1
            res = (new_input, new_clicks)
            if res not in visited:
                visited.add(res)
                stack.append(res)
    return visited


def part_one(lines: list[str]):
    nums = dfs(lines, 3)
    return sum(set(int(num) for num, c in nums))


def dfs_p2(instructions: list[str], max_width):
    visited = set()
    start = (0)
    visited.add(start)
    stack = [start]

    while stack:
        val = stack.pop()

        for instruction in instructions:
            inst = instruction.strip("[]")
            new_input = runInst(inst, val)
            # print("   New input:", new_input, "from instruction:", inst)
            if len(str(new_input)) > max_width:
                continue
            if new_input not in visited:
                visited.add(new_input)
                stack.append(new_input)
    return visited


def part_two(lines: list[str]):
    nums = dfs_p2(lines, 4)
    return sum(set(int(num) for num in nums))


if __name__ == "__main__":
    # lines = read_lines(DIR / "sample.txt")
    lines = read_lines(DIR / "input.txt")

    ts = time()
    print("Part 1:", part_one(lines))
    print(f"Runtime for Part 1: {(time() - ts) * 1000:.2f} ms")

    ts = time()
    print("Part 2:", part_two(lines))
    print(f"Runtime for Part 2: {(time() - ts) * 1000:.2f} ms")
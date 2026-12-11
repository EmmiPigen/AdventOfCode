import sys
from pathlib import Path
from time import time
import re

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


reg1 = r"(-?(?:\d+|\w+))\s+([+-])\s+(-?(?:\d+|\w+))"
reg2 = r"if acc\s+([><])\s+(-?(?:\d+))"


def process_input(lines: list[str]) -> tuple[dict, dict]:
    inputs = {}
    conds = {}
    for i, line in enumerate(lines):
        # print(f"Processing line: {line}")
        lhs, rhs = line.split(" = ")
        # print(f"\tLeft-hand side: {lhs}, Right-hand side: {rhs}")
        if "if" in line:
            match = re.search(reg1, rhs)
            match2 = re.search(reg2, rhs)
            inputs[i] = (match.group(1), match.group(2), match.group(3))
            conds[i] = (match2.group(1), match2.group(2))
        else:
            match = re.search(reg1, rhs)
            inputs[i] = (match.group(1), match.group(2), match.group(3))

    # print(inputs)
    # print(conds)
    return inputs, conds
    pass


def run_input(acc, input, cond=None):
    if cond == None:
        # print("\t\tRunning input without condition")
        if input[1] == "-":
            # print(f"\t\tSubtracting acc from {input[0]}")
            return (int(input[0])) - acc
        elif input[1] == "+":
            # print(f"\t\tAdding {input[2]} to acc")
            return acc + int(input[2])
        pass

    else:
        # print("\t\tRunning input with condition")
        if cond[0] == "<":
            # print(f"\t\tCondition: acc < {cond[1]}")
            if acc < int(cond[1]):
                return run_input(acc, input, cond=None)
        else:
            # print(f"\t\tCondition: acc > {cond[1]}")
            if acc > int(cond[1]):
                return run_input(acc, input, cond=None)
        pass

    return acc
    pass


def part_one(lines: list[str]):
    acc = 2026
    inputs, conds = process_input(lines)
    # print(f"Inputs: {inputs}")
    # print(f"Conditions: {conds}\n")
    # print(f"Initial acc value: {acc}")

    for i in range(len(lines)):
        # print(f"\tRunning input {i}: {inputs[i]}")
        acc = run_input(acc, inputs[i], conds[i] if i in conds else None)
        # print(f"New acc value: {acc}")

    return acc
    pass


def reverse_input(r, input):
    # print(input)

    match input[1]:
        case "+":
            # print(f"{acc} = acc + {input[2]}")
            return (r[0] - int(input[2]), r[1] - int(input[2]))

        case "-":
            # print(f"{acc} = {input[0]} - acc")
            return (int(input[0]) - r[1], int(input[0]) - r[0])
    pass

def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not ranges:
        return []
    ranges.sort()
    merged = [ranges[0]]
    for lo, hi in ranges[1:]:
        prev_lo, prev_hi = merged[-1]
        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    return merged

def dfs(inputs: dict, conds: dict, acc):
    visited = set()
    # visited.add(start)

    for i in range(len(inputs)):
        next_ranges = []

        for r in acc:
            rev = reverse_input(r, inputs[i])
            
            if i not in conds:
                next_ranges.append(rev)        
            elif i in conds:
                op, t = conds[i][0], int(conds[i][1])

                if op == "<": 
                    taken =  (rev[0], min(rev[1], t - 1))
                    skipped = (max(r[0], t), r[1])
                if op == ">":
                    taken = (max(rev[0], t + 1), rev[1])
                    skipped = (r[0], min(r[1], t))


                if taken[0] <= taken[1]:
                    next_ranges.append(taken)
                if skipped[0] <= skipped[1]:
                    next_ranges.append(skipped)
        acc = merge_ranges(next_ranges)
    return acc

def part_two(lines: list[str]):
    rev_lines = lines[::-1]
    inputs, conds = process_input(rev_lines)
    acc = [(2026, 2026)]
    # l = len(inputs) - 1
    # for i in range(l + 1):
    #     acc = reverse_input(acc, inputs[l - i])
    #     print(acc)

    # print(f"Inputs: {inputs}")
    # print(f"Conditions: {conds}\n")
    ids = dfs(inputs, conds, acc)

    print(f"Final ranges: {ids}")
    return sum(hi - lo + 1 for lo, hi in ids)
    pass


def run_path(lines, start):
    inputs, conds = process_input(lines)
    acc = start
    steps = [start]

    for i in range(len(inputs)):
        # print(f"\tRunning input {i}: {inputs[i]}")
        acc = run_input(acc, inputs[i], conds[i] if i in conds else None)
        steps.append(acc)
        # print(f"New acc value: {acc}")
    print(steps)


if __name__ == "__main__":
    # lines = read_lines(DIR / "sample.txt")
    lines = read_lines(DIR / "input.txt")
    # print_lines(lines)

    ts = time()
    print("Part 1:", part_one(lines))
    print(f"Runtime for Part 1: {time() - ts:.4f}s")

    ts = time()
    print("Part 2:", part_two(lines))
    print(f"Runtime for Part 2: {time() - ts:.4f}s")


# # Original attempt
# def dfs(inputs: dict, conds: dict, acc):
#     start = (0, acc)
#     s = [start]
#     visited = set()
#     # visited.add(start)

#     while s:
#         v = s.pop()
#         if v[0] == len(inputs):
#             continue
#         if v in visited:
#             continue
#         visited.add(v)
#         # print(f"Current acc value: {v}")
#         input = inputs.get(v[0])
#         cond = conds.get(v[0])
#         # print(f"\tRunning input {v[0]}: {input}")

#         # If there are a condition, the path splits into two branches, one where the condition is met and one where it is not
#         n = [(v[0] + 1, reverse_input(v[1], input))]
#         if cond != None:
#             # print(f"\t\tCondition: acc {cond[0]} {cond[1]}")
#             n.append((v[0] + 1, v[1]))
#             test = True
#             for ne in n.copy():
#                 # Checking if the condition is met for the new acc value
#                 # print(f"\t\tChecking if {ne[1]} { cond[0]} {cond[1]}")
#                 match cond[0]:
#                     case "<":
#                         res = ne[1] < int(cond[1])
#                         if not (res == test):
#                             n.remove(ne)
#                         test = not test
#                     case ">":
#                         res = ne[1] > int(cond[1])
#                         if not (res == test):
#                             n.remove(ne)
#                         test = not test

#         for ne in n:
#             if ne not in visited:
#                 # visited.add(ne)
#                 s.append(ne)
#     return visited
#     pass
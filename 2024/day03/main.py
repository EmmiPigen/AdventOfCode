import sys
from pathlib import Path
from time import time
import re


DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def part_one(lines: list[str]):
    mults = []
    for line in lines:
        # print(line)
        re1 = r"mul\(\d+,\d+\)"
        matchs = re.findall(re1, line)
        # print(match)
        for match in matchs:
            mults.append(match)    # grid_print(mults)
    results = []
    for mult in mults:
        # print(mult)
        re2 = r"\d+"
        nums = re.findall(re2, mult)
        results.append(int(nums[0]) * int(nums[1]))
        pass

    return sum(results)
    pass


def part_two(lines: list[str]):
    mults = []
    for line in lines:
        # print(line)
        re1 = r"mul\(\d+,\d+\)|do\(\)|don't\(\)"
        re12 = r"do\(\)"
        re13 = r"don't\(\)"
        
        matchs = re.findall(re1, line)
        # print(match)
        for match in matchs:
            mults.append(match)    # grid_print(mults)
    results = []
    cond = True
    for mult in mults:
        # print(mult)
        if "don't()" in mult:
            cond = False
            continue
        if "do()" in mult:
            cond = True
            continue

        if cond:
          re2 = r"\d+"
          nums = re.findall(re2, mult)
          results.append(int(nums[0]) * int(nums[1]))

    return sum(results)
    pass


if __name__ == "__main__":
    # lines = read_lines(DIR / "sample.txt")
    lines = read_lines(DIR / "input.txt")
    # print_lines(lines)

    ts = time()
    print("Part 1:", part_one(lines))
    print(f"Runtime for Part 1: {(time() - ts) * 1000:.2f} ms")

    ts = time()
    print("Part 2:", part_two(lines))
    print(f"Runtime for Part 2: {(time() - ts) * 1000:.2f} ms")

import sys
from pathlib import Path
from time import time

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def splitLine(line, splits):
    items = list(line)
    return [items[i::splits] for i in range(splits)]


def part_one(lines: list[str]):
    # print_lines(lines)

    inst = 0
    for line in lines:
        for i in range(len(line)):
            lists = splitLine(line, i + 1)
            # print(f"{line} => {lists}")

            if not all(len(set(lst) - {"?"}) <= 1 for lst in lists):
                # print("     Not all matching")
                continue

            # print("     Matching or \"?\"")
            inst += len(lists)
            # print(f"     Inst: {inst}")
            break

    return inst
    pass


def part_two(lines: list[str]):
    line = ""
    for l in lines:
        line += l

    return part_one([line])
    pass


if __name__ == "__main__":
    # lines = read_lines(DIR / "sample.txt")
    lines = read_lines(DIR / "input.txt")

    ts = time()
    print("Part 1:", part_one(lines))
    print(f"Runtime for Part 1: {(time() - ts) * 1000:.2f} ms")

    ts = time()
    print("Part 2:", part_two(lines))
    print(f"Runtime for Part 2: {(time() - ts) * 1000:.2f} ms")

import sys
from pathlib import Path
from time import time

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def part_one(lines: list[str]):
    points = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                points.add((r, c))

    points_list = sorted(points)
    # print(points_list)
    # squarelist = set()
    squares = 0

    for i in range(len(points_list)):
        r1, c1 = points_list[i]
        for j in range(i + 1, len(points_list)):
            r2, c2 = points_list[j]
            # print(f"({r1}, {c1}) -> ({r2}, {c2})")
            delta_r = r2 - r1
            delta_c = c2 - c1

            if (delta_r < 0 or delta_c < 0):
                # print("  Skipping, negative delta")
                continue

            if abs(delta_r) == abs(delta_c):
                # print(f"  delta_r: {delta_r}, delta_c: {delta_c}")
                if (r2, c1) in points and (r1, c2) in points:
                    # print(f"  Found square: ({r1}, {c1}), ({r1}, {c2}), ({r2}, {c1}), ({r2}, {c2})")
                    squares += 1

    return squares
    pass


def part_two(lines: list[str]):
    points = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                points.add((r, c))

    points_list = sorted(points)
    squares = set()

    for i in range(len(points_list)):
        r1, c1 = points_list[i]
        for j in range(i + 1, len(points_list)):
            r2, c2 = points_list[j]
            # print(f"({r1}, {c1}) -> ({r2}, {c2})")
            
            delta_r = r2 - r1
            delta_c = c2 - c1
                        
            p3 = (r1 + delta_c, c1 - delta_r)
            p4 = (r2 + delta_c, c2 - delta_r)

            # print(f"  p3: {p3}, p4: {p4}")

            if p3 in points and p4 in points and (p3 != (r1, c1) and p4 != (r2, c2)):
                # print(f"  Found square: ({r1}, {c1}), ({r2}, {c2}), {p3}, {p4}")
                square = tuple(sorted([(r1, c1), (r2, c2), p3, p4]))
                squares.add(square)              

            

  

    return (len(squares))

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

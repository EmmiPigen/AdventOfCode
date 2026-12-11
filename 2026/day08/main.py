import sys
from pathlib import Path
from time import time
import math

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def parse_input(lines: list[str]):
    seed = lines[0].split(" ")[-1]
    start = int(lines[1].split(": ")[-1])
    length = int(lines[2].split(": ")[-1])
    print(f"Seed: {seed}, Start: {start}, Length: {length}")

    return seed, start, length


def part_one(lines: list[str]):
    seed, start, length = parse_input(lines)

    pass_string = seed
    N = 1
    while len(pass_string) <= start + length:
        # for i in range(3):
        letters = list(pass_string)[N - 1: (N - 1) + N]
        letters.reverse()
        # print(f"Letters: {letters}")

        for letter in letters:
            # print(f"Letter: {letter}")
            pass_string = pass_string + letter

        # print(f"Pass String: {pass_string}")
        N += 1

    password = list(pass_string)[start - 1: start - 1 + length]

    return "".join(password)
    pass


def part_two(lines: list[str]):
    seed, start, length = parse_input(lines)
    w = 100000000000000
    # last = start + length - 1
    # seed_L = len(seed)

    # n = math.ceil((-1 + math.sqrt(1 + 8 * (last - seed_L))) / 2)
    # print("Smallest n such that length of pass_string >= last: ", n)

    def recur(index: int):
        if index < len(seed):
            return seed[index]
        curr = index - len(seed)
        triangular_root = int(math.sqrt(8 * curr + 1) - 1) // 2
        row_start = (triangular_root * (triangular_root + 1)) // 2
        offset = curr - row_start
        reverse_offset = triangular_root - offset
        next_val = triangular_root + reverse_offset

        return recur(next_val)

    password = "".join(
        (recur(i + w) for i in range(start - 1, length + start - 1))
    )
    return password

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

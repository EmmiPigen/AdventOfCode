import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parent))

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

            # should_break = False
            # for list in lists:
            #     l = set(list)
            #     print(l)
            #     if len(l) > 2 or (len(l) == 2 and "?" not in l):
            #         print("Not all matching")
            #         break

            #     if (len(l) == 2 and "?" in l) or len(l) == 1:
            #         should_break = True

            # if should_break:
            #     print("Breaking")
            #     break

            # inst += len(lists)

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

    print("Part 1:", part_one(lines))
    print("Part 2:", part_two(lines))

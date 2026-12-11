import sys
from pathlib import Path
from time import time


DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def check_dir(ls: list[str]):
    if len(ls) != 2:
        raise ValueError(f"Expected 2 levels, got {len(ls)}: {ls}")
    l1 = int(ls[0])
    l2 = int(ls[1])
    if abs(l1 - l2) > 3:
        return "e"
    if l1 < l2:
        return "i"
    elif l1 > l2:
        return "d"
    elif l1 == l2:
        return "e"
    pass


def part_one(lines: list[str]):
    safe = 0
    # print(len(lines))
    for line in lines:
        # print("Line:", line)
        levels = line.split(" ")
        # print("Levels:", levels)
        dir = check_dir(levels[0:2])
        # print("   Direction:", dir)
        if dir == "e":
            continue
        is_safe = True
        for i in range(len(levels) - 2):
            lx = int(levels[i + 1])
            ly = int(levels[i + 2])
            # print("\tComparing:", lx, ly)
            res = ly - lx
            if res == 0:
                is_safe = False
                # print("\t\tEqual levels, not safe")
                break
            match dir:
                # case "i" if res > 0 and res <= 3:
                # print("\t\tIncreasing, and less than or equal to 3")
                case "i" if res < 0:
                    # print("\t\tIncreasing, but decreasing")
                    is_safe = False
                    break
                case "i" if res > 0 and res > 3:
                    # print("\t\tIncreasing, but more than 3")
                    is_safe = False
                    break
                # case "d" if res < 0 and abs(res) <= 3:
                    # print("\t\tDecreasing, and less than or equal to 3")
                case "d" if res > 0:
                    # print("\t\tDecreasing, but increasing")
                    is_safe = False
                    break
                case "d" if res < 0 and abs(res) > 3:
                    # print("\t\tDecreasing, but more than 3")
                    is_safe = False
                    break

        if is_safe:
            # print("Report is safe")
            safe += 1

    return safe
    pass


def check_safe_dir(levels: list[int]):
    l1, l2 = levels[0:2]
    # print(f"\tChecking safe dir for {l1}, {l2}")
    res = l2 - l1

    match res:
        case 0:
            # print("\t\tEqual levels, not safe")
            return "e", levels
        case res if res > 0 and res <= 3:
            # print("\t\tIncreasing, and in safe steps")
            return "i", levels
        case res if res < 0 and abs(res) <= 3:
            # print("\t\tDecreasing, and in safe steps")
            return "d", levels

    return "e", levels
    pass


def check_if_safe(levels: list[int]):
    global fixed
    dir, levels = check_safe_dir(levels)
    # print("Returned dir:", dir, "levels:", levels)
    if dir == "e" and fixed:
        # print("\tReport is not safe, even after fixing")
        return False
    elif dir == "e" and not fixed:
        # print("\tReport is not safe, but attempting to fix")
        fixed = True
        # remove the first level and check again
        return check_if_safe(levels[1:]) or check_if_safe(levels[0:1] + levels[2:])

    # Checking the rest of the levels
    if dir == "i" or dir == "d":
        valid_steps = (1, 2, 3) if dir == "i" else (-1, -2, -3)

        for i in range(len(levels) - 2):
            lx, ly = levels[i + 1], levels[i + 2]
            # print("\tComparing:", lx, ly)
            res = ly - lx

            match res:
                case res if res in valid_steps:
                    pass
                    # print("\t\tValid step")
                case res if res not in valid_steps:
                    if fixed:
                        # print("\t\tInvalid step, and already fixed, report is not safe")
                        return False
                    if not fixed:
                        # print("\t\tInvalid step, but not fixed yet, fixing")
                        fixed = True
                        # Removing lx
                        # print("\t\tRemoving level:", lx)
                        return check_if_safe(levels[0:i + 1] + levels[i + 2:]) or check_if_safe(levels[0:i + 2] + levels[i + 3:]) or (i == 0 and check_if_safe(levels[1:]))

    else:
        # How did we get here? If dir is "e" and fixed is True, we should have returned False already.
        # print("\t\tUnexpected case: dir is 'e' and fixed is True, report is not safe")
        return False

    return True
    pass


fixed = False


def part_two(lines: list[str]):
    global fixed
    safe = 0
    for line in lines:
        fixed = False
        levels = [int(x) for x in line.split(" ")]
        # print(f"Line {lines.index(line) + 1}: {levels}")
        is_safe = check_if_safe(levels)

        # print("Line number:", lines.index(line))
        # fixed, is_safe = False, True
        # levels = [int(x) for x in line.split(" ")]
        # # dir = check_dir(levels[0:2])
        # if (dir := check_dir(levels[0:2])) == "e":
        #     levels.pop(0)
        #     fixed = True
        #     dir = check_dir(levels[0:2])
        # if dir == "e":
        #     print("Report is not safe, even after fixing")
        #     continue

        # valid_steps = (1, 2, 3) if dir == "i" else (-1, -2, -3)
        # # print(levels)
        # for i in range(len(levels) - 2):
        #     lx, ly = levels[i + 1], levels[i + 2]
        #     res = ly - lx
        #     print("\tComparing:", lx, ly)

        #     match fixed:
        #         case False if res not in valid_steps:
        #               print("\t\tInvalid step, but not fixed yet, fixing")
        #               fixed = True
        #               levels[i + 2] = lx
        #               # levels.pop(levels.index(ly))
        #               print("\t\tFixed levels:", levels)
        #         case True if res not in valid_steps:
        #             print("\t\tInvalid step, and already fixed, report is not safe")
        #             is_safe = False
        #             break

        if is_safe:
            # print(f"Report {lines.index(line) + 1} is safe")
            safe += 1
        if not is_safe:
            # print(f"Report {lines.index(line) + 1} is not safe")
            pass

    return safe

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

import sys
from pathlib import Path
from collections import defaultdict
import re
import z3
from fractions import Fraction
from time import time

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402

coord1 = r"(\w+)\s+is at\s+(-?\d+),(-?\d+)"
coord2 = r"(\w+)\s+is\s+([+-]\d+),([+-]\d+)\s+from\s+(\w+)"
coord3 = r"(\w+)\s+is between\s+(\w+) and\s+(\w+)"


def coordsLists(lines: list[str], end: str):
    coords = {}
    coords_rel = {}
    coords_bet = {}

    for line in lines:
        if "at" in line:
            # print("line includes coords")
            match = re.search(coord1, line)
            coords[match.group(1)] = (int(match.group(2)), int(match.group(3)))
            # print(match.group(3))
        elif "between" in line:
            # print("line includes two points")
            match = re.search(coord3, line)
            # print(match.group(1))
            coords_bet[match.group(1)] = (match.group(2), match.group(3))
        elif "from" in line:
            # print("point is away from other point")
            match = re.search(coord2, line)
            coords_rel[match.group(1)] = (
                int(match.group(2)), int(match.group(3)), match.group(4))
            # print(match.group(1))
        else:
            print("Something went wrong")
    print("Length of coords before:", len(coords))

    while end not in coords:
        progress = False

        for name, (dx, dy, ref) in list(coords_rel.items()):
            if ref in coords:
                x, y = coords[ref]
                coords[name] = (x + dx, y + dy)
                del coords_rel[name]
                progress = True

            # print("Length of coords after relatives:", len(coords))

        for name, (c1, c2) in list(coords_bet.items()):
            # print(f"Checking {name} between {c1} and {c2}")
            if c1 in coords and c2 in coords:
                x1, y1 = coords[c1]
                x2, y2 = coords[c2]

                coords[name] = (int((x1 + x2) // 2), int((y1 + y2) // 2))
                del coords_bet[name]
                progress = True

        if not progress:
            break
    print("Length of coords after betweens:", len(coords))
    return coords, coords_rel, coords_bet


def part_one(lines: list[str]):
    coords, _, _ = coordsLists(lines, "SHOVEL")

    # print(coords.get("SHOVEL"))
    return coords.get("SHOVEL")
    pass


def buildCoords(lines: list[str]):
    x_equations = []
    y_equations = []

    for line in lines:
        name, inst = line.strip().split("is", 1)
        # print(f"{name} is {inst}")

        # print(inst.split())

        match inst.split():
            case ["at", coords]:
                # HQ is at 16286,14946
                x, y = coords.split(',')
                # print(f"{name} is at {x}, {y}")
                x_equations.append(
                    ({f"{name.strip()}.x": Fraction(1)}, Fraction(x)))
                y_equations.append(
                    ({f"{name.strip()}.y": Fraction(1)}, Fraction(y)))

            case [coord_rel, "from", ref]:
                # QHCN is -206,-74 from VVD
                dx, dy = coord_rel.split(",")
                # print(f"{name} is {dx}, {dy} from {ref}")
                x_equations.append(({
                    f"{name.strip()}.x": Fraction(1), f"{ref.strip()}.x": Fraction(-1)}, Fraction(dx)
                ))
                y_equations.append(({
                    f"{name.strip()}.y": Fraction(1), f"{ref.strip()}.y": Fraction(-1)}, Fraction(dy)
                ))

            case ["between", c1, "and", c2]:
                # SDVH is between NPCT and QSR
                # print(f"{name} is between {c1} and {c2}")
                x_equations.append(({
                    f"{name.strip()}.x": Fraction(2), f"{c1.strip()}.x": Fraction(-1), f"{c2.strip()}.x": Fraction(-1)},
                    Fraction(0)))
                y_equations.append(({
                    f"{name.strip()}.y": Fraction(2), f"{c1.strip()}.y": Fraction(-1), f"{c2.strip()}.y": Fraction(-1)},
                    Fraction(0)))

    # for name, (x, y) in list(coords.items()):
    #     # print(f"{name} is at {x}, {y}")
    #     x_equations.append(({f"{name}.x": Fraction(1)}, Fraction(x)))
    #     y_equations.append(({f"{name}.y": Fraction(1)}, Fraction(y)))

    # for name, (dx, dy, ref) in list(coords_rel.items()):
    #     # print(f"{name} is {dx}, {dy} from {ref}")
    #     x_equations.append(
    #         ({f"{name}.x": Fraction(1), f"{ref}.x": Fraction(-1)}, Fraction(dx)))
    #     y_equations.append(
    #         ({f"{name}.y": Fraction(1), f"{ref}.y": Fraction(-1)}, Fraction(dy)))

    # for name, (c1, c2) in list(coords_bet.items()):
    #     x_equations.append(
    #         ({f"{name}.x": Fraction(2), f"{c1}.x": Fraction(-1), f"{c2}.x": Fraction(-1)}, Fraction(0)))
    #     y_equations.append(
    #         ({f"{name}.y": Fraction(2), f"{c1}.y": Fraction(-1), f"{c2}.y": Fraction(-1)}, Fraction(0)))

    # if len(x_equations) == len(y_equations) and len(x_equations) == len(coords) + len(coords_rel) + len(coords_bet):
    #     print("All equations are consistent.")

    # print("x_equations:", x_equations[-1])
    # print("y_equations:", y_equations[-6])
    return x_equations, y_equations
    pass


def solve_eqs(eqs: list[tuple[dict[str, Fraction], Fraction]]):
    pivots: dict[str, tuple[dict[str, Fraction], Fraction]] = {}

    for orig_row, rhs in eqs:
        row = dict(orig_row)
        # print(f"Processing row: {row} = {rhs}")

        while True:
            existing = next((v for v in row if v in pivots), None)

            if existing is None:
                # print(f"No existing pivot found for row: {row} = {rhs}")
                break
            factor = row.pop(existing)
            p_row, p_rhs = pivots[existing]
            rhs -= factor * p_rhs

            for var, val in p_row.items():
                new_val = row.get(var, Fraction(0)) - factor * val

                if new_val == 0:
                    row.pop(var, None)
                else:
                    row[var] = new_val
        if not row:
            continue

        pivot_var = next(iter(row))
        scale = row.pop(pivot_var)
        row = {var: val / scale for var, val in row.items()}
        rhs /= scale
        pivots[pivot_var] = (row, rhs)
        # print(f"Added pivot: {pivot_var} = {row} = {rhs}")

    solution: dict[str, Fraction] = {}
    for pivot_var, (row, rhs) in reversed(pivots.items()):
        if all(var in solution for var in row):
            solution[pivot_var] = rhs - \
                sum(val * solution[var] for var, val in row.items())

    return solution

    pass

def solve_z3(lines: list[str], target: str):
    s = z3.Solver()
    xs = {}
    ys = {}

    def get_var(name: str):
        name=name.strip()
        if name not in xs:
            xs[name] = z3.Real(f"{name}.x")
            ys[name] = z3.Real(f"{name}.y")
        return xs[name], ys[name]

    for line in lines: 
        name, inst = line.strip().split(" is ", 1)
        nx, ny = get_var(name)

        match inst.split():
            case ["at", coords]:
                x, y = map(int, coords.split(','))
                s.add(nx == x, ny == y)   
            case [coord_rel, "from", ref]:
                dx, dy = map(int, coord_rel.split(","))
                rx, ry = get_var(ref)
                s.add(nx == rx + dx, ny == ry + dy)

            case ["between", c1, "and", c2]:
                cx1, cy1 = get_var(c1)
                cx2, cy2 = get_var(c2)
                s.add(2 * nx == cx1 + cx2, 2 * ny == cy1 + cy2)

    assert s.check() == z3.sat
    # m = s.model().eval(xs[target]), s.model().eval(ys[target])
    m = s.model().eval(xs[target]), s.model().eval(ys[target])

    # return m[xs[target], m[ys[target]]]
    return m
    pass

def part_two(lines):
    # x_eq, y_eq = buildCoords(lines)
    # x_res = solve_eqs(x_eq)["SHOVEL.x"]
    # y_res = solve_eqs(y_eq)["SHOVEL.y"]
    x_res, y_res = solve_z3(lines, "X")

    return(x_res, y_res)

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

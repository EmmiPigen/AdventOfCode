import sys
from pathlib import Path
from time import time
from itertools import combinations

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print, make_grid  # noqa: E402


def calc_print_time(tileLoc,  tile: str):
    factor = 1 + (tileLoc[0] * 1) + (tileLoc[1] * 1000)
    # print(f"Tile {tile} at {tileLoc} has factor {factor}")
    match tile:
        case "|":
            return factor * 2
        case "-":
            return factor * 3
        case "F":
            return factor * 5
        case "7":
            return factor * 7
        case "L":
            return factor * 11
        case "J":
            return factor * 13

    # No added time for obstructions or unknown tiles
    return 0
    pass


def calc_total_print_time(mainboard):
    print_time = 0
    for i in range(len(mainboard)):
        for j in range(len(mainboard[i])):
            # print(f"Checking tile at {i},{j} ({mainboard[i][j]})")
            print_time += calc_print_time([i, j], mainboard[i][j])
    return print_time


# F connects to right and below tile
# 7 connects to left and below tile
# L connects to right and above tile
# J connects to left and above tile


DIRS = {
    "U": (-1, 0),
    "R": (0, 1),
    "D": (1, 0),
    "L": (0, -1)
}

OPPOSITE = {
    "U": "D",
    "D": "U",
    "L": "R",
    "R": "L",
}

CONNECTORS = {
    "-": ["L", "R"],
    "|": ["D", "U"],
    "F": ["D", "R"],
    "7": ["D", "L"],
    "L": ["R", "U"],
    "J": ["L", "U"]
}

dirs_to_tile = {tuple(sorted(dirs)): tile for tile, dirs in CONNECTORS.items()}


def part_one(lines: list[str]):
    mainboard = make_grid(lines)
    # grid_print(mainboard)

    rows, cols = len(mainboard), len(mainboard[0])

    while True:
        progress = False
        for r in range(len(mainboard)):
            for c in range(len(mainboard[r])):
                if mainboard[r][c] != ".":
                    continue
                must, maybe = set(), set()
                # print(f"Checking tile at {r},{c}")
                for d, (dr, dc) in DIRS.items():
                    # print(f"  Checking direction {d}")
                    nr = r + dr
                    nc = c + dc

                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    nb = mainboard[nr][nc]
                    if nb == ".":
                        maybe.add(d)
                    elif nb in CONNECTORS and OPPOSITE[d] in CONNECTORS[nb]:
                        must.add(d)

                poss = must | maybe
                # print(f"  Possible directions: {poss}")

                if len(must) == 2:
                    # print(f"Two must directions, adding tile")
                    progress = True
                    mainboard[r][c] = dirs_to_tile[tuple(sorted(must))]
                if len(poss) == 2:
                    # print(f"Only two possible directions, adding tile")
                    progress = True
                    mainboard[r][c] = dirs_to_tile[tuple(sorted(poss))]

        if not progress:
            break

    return calc_total_print_time(mainboard), mainboard
    pass


def closes_premature_loop(mainboard, start_r, start_c, d1, target_size):
    prev = (start_r, start_c)
    curr = (start_r + DIRS[d1][0], start_c + DIRS[d1][1])
    curr_dir = d1
    steps = 1

    while mainboard[curr[0]][curr[1]] in CONNECTORS:

        # Every placed pipe has 2 connections; one goes back to prev, follow the other
        tile = mainboard[curr[0]][curr[1]]
        tile_dirs = CONNECTORS[tile]

        # print(f"At {curr}, tile={tile}, dirs={tile_dirs}, prev={prev}, steps={steps}")

        new_dir = tile_dirs[0] if tile_dirs[0] != OPPOSITE[curr_dir] else tile_dirs[1]
        curr_dir = new_dir
        next_tile = (curr[0] + DIRS[new_dir][0], curr[1] + DIRS[new_dir][1])

        prev = curr
        curr = next_tile
        steps += 1
        if curr == (start_r, start_c):
            return (steps < target_size)

        # print(f"At {curr}, next_dirs={next_tile}")

    # If we exit the loop, we hit a dead end, so no premature loop
    return False


def get_poss_tiles(mainboard, r, c, target_size):
    global rows, cols
    # if mainboard[r][c] != ".":
    #     return
    must, maybe = set(), set()

    for d, (dr, dc) in DIRS.items():
        # print(f"  Checking direction {d}")
        nr = r + dr
        nc = c + dc

        if not (0 <= nr < rows and 0 <= nc < cols):
            continue
        nb = mainboard[nr][nc]
        if nb == ".":
            maybe.add(d)
        elif nb in CONNECTORS and OPPOSITE[d] in CONNECTORS[nb]:
            must.add(d)
    poss = must | maybe
    # print(f"At {r},{c}, must={must}, maybe={maybe}, poss={poss}")

    if len(must) > 2 or len(poss) < 2:
        return []

    pair = []
    if len(must) == 2:
        # print(f"Two must directions, adding tile at {r},{c}")
        pair.append(list(must))
    if len(must) == 1:
        # print(f"One must direction, testing both possibilities at {r},{c}")
        for d in maybe:
            # print(f"Testing must={must} with maybe={d}")
            pair.append(list(must | {d}))
    if len(must) == 0:
        # print(f"No must directions, testing all possibilities at {r},{c}")
        for com in combinations(maybe, 2):
            pair.append(com)
            # pair.append(dirs_to_tile[tuple(sorted(c))])

    # print(pair)
    allowed = []
    for d1, d2 in pair:
        # print(f"Testing pair {d1},{d2} at {r},{c}")
        if d1 in must and d2 in must and closes_premature_loop(mainboard, r, c, d1, target_size):
            # print(f"Pair {d1},{d2} at {r},{c} closes a premature loop, skipping")
            continue
        tile = dirs_to_tile[tuple(sorted({d1, d2}))]
        allowed.append(tile)
    return (allowed)


def undo(mainboard, dots, changed):
    for r, c in changed:
        mainboard[r][c] = "."
        dots.add((r, c))


def propagate(mainboard, seed_cells, dots, target_size):
    global rows, cols
    changed = []
    queue = list(seed_cells)
    is_queue = set(seed_cells)

    while queue:
        r, c = queue.pop()
        is_queue.discard((r, c))
        if mainboard[r][c] != ".":
            continue
        allowed = get_poss_tiles(mainboard, r, c, target_size)
        if len(allowed) == 0:
            undo(mainboard, dots, changed)
            return None
        if len(allowed) == 1:
            # print(f"Only one allowed tile {allowed[0]} at {r},{c}, placing it")
            mainboard[r][c] = allowed[0]
            dots.remove((r, c))
            changed.append((r, c))
            for dr, dc in DIRS.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and mainboard[nr][nc] == "." and (nr, nc) not in is_queue:
                    queue.append((nr, nc))
                    is_queue.add((nr, nc))

    return changed


def solve(mainboard: list[list[str]], seed_cells, dots: set, target_size: int):
    global rows, cols
    changed = propagate(mainboard, seed_cells, dots, target_size)
    if changed is None:
        return False

    if not dots:
        return True

    best_cell = None
    best_candidates = None

    for r, c in sorted(dots):
        candidates = get_poss_tiles(mainboard, r, c, target_size)
        if len(candidates) == 0:
            undo(mainboard, dots, changed)
            return False
        if len(candidates) == 1:
            if solve(mainboard, [(r, c)], dots, target_size):
                return True
                best_candidates = candidates
            undo(mainboard, dots, changed)
            return False

        if best_cell == None or len(candidates) < len(best_candidates):
            best_cell = (r, c)
            best_candidates = candidates
            if len(best_candidates) == 2:
                break
    r, c = best_cell
    for tile in best_candidates:
        mainboard[r][c] = tile
        dots.remove((r, c))

        neighbors = [
            (r + dr, c + dc)
            for dr, dc in DIRS.values()
            if 0 <= r + dr < rows and 0 <= c + dc < cols and mainboard[r + dr][c + dc] == "."
        ]
        if solve(mainboard, neighbors, dots, target_size):
            return True
        mainboard[r][c] = "."
        dots.add((r, c))

    undo(mainboard, dots, changed)
    return False
    pass


rows, cols = 0, 0


def part_two(mainboard_p1: list[list[str]]):
    global rows, cols
    mainboard = mainboard_p1
    rows, cols = len(mainboard), len(mainboard[0])
    target_size = sum(cell != "#" for row in mainboard for cell in row)
    dots = {(r, c) for r in range(rows)
            for c in range(cols) if mainboard[r][c] == "."}

    solve(mainboard, list(dots), dots, target_size)
    # grid_print(mainboard)

    return calc_total_print_time(mainboard)
    pass


if __name__ == "__main__":
    # lines = read_lines(DIR / "sample.txt")
    lines = read_lines(DIR / "input.txt")
    # print_lines(lines)

    ts = time()
    p1 = part_one(lines)
    print("Part 1:", p1[0])
    print(f"Runtime for Part 1: {time() - ts:.4f}s")

    ts = time()
    print("Part 2:", part_two(p1[1]))
    print(f"Runtime for Part 2: {time() - ts:.4f}s")


# left_connects_left = ["F", "L", "-"]
# right_connects_right = ["7", "J", "-"]
# up_connects_up = ["F", "7", "|"]
# down_connects_down = ["L", "J", "|"]

# Check if the tiles in a given state makes a specific connections to each other, like if to the left is an L and to the right is a J, then the tile in the middle must be a - to connect them. From a set of dirs
# def checkState(grid, tileLoc, dirs):
#     left_tile = ""
#     right_tile = ""
#     up_tile = ""
#     down_tile = ""
#     for dir in dirs:
#         match dir:
#             case "L":
#                 left_tile = grid[tileLoc[0]][tileLoc[1] - 1]
#             case "R":
#                 right_tile = grid[tileLoc[0]][tileLoc[1] + 1]
#             case "U":
#                 up_tile = grid[tileLoc[0] - 1][tileLoc[1]]
#             case "D":
#                 down_tile = grid[tileLoc[0] + 1][tileLoc[1]]

#     print(
#         f"Checking state at {tileLoc} with dirs {dirs}: left={left_tile}, right={right_tile}, up={up_tile}, down={down_tile}")
#     if left_tile in left_connects_left and right_tile in right_connects_right:
#         grid[tileLoc[0]][tileLoc[1]] = "-"
#     if up_tile in up_connects_up and down_tile in down_connects_down:
#         grid[tileLoc[0]][tileLoc[1]] = "|"

#     pass

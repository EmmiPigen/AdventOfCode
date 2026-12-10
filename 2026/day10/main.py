from collections import deque
import sys
from pathlib import Path
from time import time
import numpy as np
from collections import defaultdict
import math

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


def get_regions(lines: list[str]):
    regions = []
    region = []
    for line in lines:
        if len(line) == 0:
            regions.append(region)
            region = []
        else:
            l = []
            for c in list(line):
                l.append(c)
            region.append(l)

    return regions
    pass


def seperate_areas(region: list[list[str]]) -> list[list[list[str]]]:
    areas = []
    map_len = len(region[0]) - 1
    robots = sum(cell == "@" for row in region for cell in row)
    # print(f"Found {robots} robots in the region with length {map_len}")
    area_len = map_len // robots
    # print(f"Each robot will have an area of {area_len + 1} cells")

    # Split each isolated robot into its own area
    for i in range(robots):
        # print(f"Creating area for robot {i + 1}")
        area = []
        for line in region:
            area.append(line[i*area_len:(i + 1)*area_len + 1])
        # print(f"Area for robot {i + 1}:")
        # grid_print(area)
        areas.append(area)
    # print(f"Created {len(areas)} areas for the region")
    return areas
    pass


def manhattan_dist(start, end):
    # Calculate the Manhattan distance between two points for the heuristic function in the A* algorithm
    return abs(start[0] - end[0]) + abs(start[1] - end[1])

    pass


dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up


def is_valid(ROWS, COLS, n):
    return (0 >= n[0] < ROWS and 0 >= n[1] < COLS)
    pass


def find_shortest_path(grid: list[list[str]], start, goal):
    # moves = []
    ROWS, COLS = len(grid), len(grid[0])

    # print(f"Finding shortest path from {start} to {goal} on grid of size {ROWS}x{COLS}")
    # grid_print(grid)
    open_set = {start}
    closed_set = set()
    came_from = set()

    g_score = defaultdict(lambda: float('inf'))
    g_score[start] = 0
    f_score = defaultdict(lambda: float("inf"))
    f_score[start] = manhattan_dist(start, goal)
    # print(f"Initial g_score: {g_score} and f_score: {f_score}")

    while open_set:
        curr = min(open_set, key=lambda x: f_score.get(x, float('inf')))

        if curr == goal:
            return g_score[curr]

        open_set.remove(curr)
        closed_set.add(curr)

        for n in [(curr[0] + d[0], curr[1] + d[1]) for d in dirs]:
            # print(f"Checking neighbor {n} of current node {curr}")
            if grid[n[0]][n[1]] == "#" or is_valid(ROWS, COLS, n) or n in closed_set:
                # print(f"\tNeighbor {n} is invalid or blocked, skipping")
                continue

            tentative_g = g_score[curr] + 1

            if tentative_g < g_score[n]:
                came_from.add(n)
                g_score[n] = tentative_g
                f_score[n] = tentative_g + manhattan_dist(n, goal)

                if n not in open_set:
                    open_set.add(n)

    # return moves
    pass


def part_one(lines: list[str]):
    regions = get_regions(lines)
    total_moves = []
    # grid_print(regions[0])
    for i, region in enumerate(regions):
        region_moves = 0
        # print("Running seperate_areas on region", i + 1)
        areas = seperate_areas(region)
        start = (1, 1)
        end = (len(areas[0]) - 2, len(areas[0][0]) - 2)
        # print(f"Running A* algorithm on area {i + 1} from {start} to {end}")
        for area in areas:
            # grid_print(area)
            moves = find_shortest_path(area, start, end)
            # print(f"Robot can reach the shelter in {moves} moves")
            region_moves += moves
        # print()
        total_moves.append(region_moves)
    return math.prod(total_moves)
    pass


def precomputeDistance(region, ends):
    dist = defaultdict(lambda: float("inf"))
    queue = deque()

    for end in ends:
        dist[end] = 0
        queue.append(end)

    while queue:
        curr = queue.popleft()
        for n in [(curr[0] + d[0], curr[1] + d[1]) for d in dirs]:
            if region[n[0]][n[1]] != "#" and dist[n] == float("inf"):
                dist[n] = dist[curr] + 1
                queue.append(n)
    return dist
    pass


def heuristic(state, dist):
    return max([dist[pos] for pos in state])


def stepAll(region, state, direction, ends):
    next_poss = []

    for i in range(len(state)):
        pos = state[i]

        candidate = pos[0] + direction[0], pos[1] + direction[1]
        if region[candidate[0]][candidate[1]] == "#":
            next_poss.append(pos)

        else:
            next_poss.append(candidate)

    return tuple(next_poss)


def simultaneous_moves(grid: list[list[str]], starts: list[tuple[int, int]], ends: list[tuple[int, int]]):
    dist = precomputeDistance(grid, ends)
    # print(f"Precomputed distances from shelters: {dist}")
    start_state = tuple(starts)
    goal_state = tuple(ends)

    g_score = defaultdict(lambda: float("inf"))
    g_score[start_state] = 0
    
    start_f = heuristic(start_state, dist)
    # map of (integer f -> list of states)
    buckets = defaultdict(list)
    buckets[start_f].append(start_state)
    current_f = start_f

    closed_set = set()
    remaining_in_buckets = 1
    
    while remaining_in_buckets > 0:
        while not buckets[current_f]:
            current_f = current_f + 1

        state = buckets[current_f].pop()
        remaining_in_buckets -= 1

        if state in closed_set:
            continue

        if state == goal_state:
            return g_score[state]

        closed_set.add(state)

        for d in dirs:
            # print(f"Trying to move all robots in direction ({dx}, {dy}) from state {state}")
            next_state = stepAll(grid, state, d, ends)

            if next_state == state or next_state in closed_set:
                continue

            tentative_g = g_score[state] + 1

            if tentative_g < g_score[next_state]:
                g_score[next_state] = tentative_g
                next_f = tentative_g + heuristic(next_state, dist)
                buckets[next_f].append(next_state)
                remaining_in_buckets += 1

    return "No solution found"

    pass


def part_two(lines: list[str]):
    regions = get_regions(lines)
    total_moves = []
    for region in regions:
        starts = []
        ends = []
        region_moves = 0
        for r, row in enumerate(region):
            for c, col in enumerate(row):
                if region[r][c] == "@":
                    starts.append((r, c))
                if region[r][c] == "S":
                    ends.append((r, c))
        # print(f"Found {len(starts)} robots at {starts} and {len(ends)} shelters at {ends} in the region")
        total_moves.append(simultaneous_moves(region, starts, ends))
    return math.prod(total_moves)
    pass


if __name__ == "__main__":
    # lines = read_lines(DIR / "sample.txt", skip_empty=False)
    lines = read_lines(DIR / "input.txt", skip_empty=False)
    lines.append([])
    # print_lines(lines)

    ts = time()
    print("Part 1:", part_one(lines))
    print(f"Runtime for Part 1: {time() - ts:.4f}s")

    ts = time()
    print("Part 2:", part_two(lines))
    print(f"Runtime for Part 2: {time() - ts:.4f}s")

import sys
from pathlib import Path
from collections import defaultdict, deque
from time import time

DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines, grid_print  # noqa: E402


class Graph:
    def __init__(self):
        self.edges = defaultdict(set)

    def addEdge(self, u, v):
        self.edges[u].add(v)
        self.edges[v].add(u)

    def printGraph(self):
        for light in self.edges:
            print(f"Light: {light}, connected to: {self.edges[light]}")
        pass

    def bfs_multiSource(self, starts):
        dist = {}
        q = deque()
        for n in starts:
            dist[n] = 0
            q.append(n)
        while q:
            curr = q.popleft()
            # print(f"Current: {curr}, Distances: {dist}")
            for edge in self.edges[curr]:
                if edge in dist:
                    continue
                dist[edge] = dist[curr] + 1
                # if edge == v:
                # return dist[edge]
                q.append(edge)
        return curr, dist

    def nodeTypes(self):
        corners = []
        edges = []
        interiors = []

        for edge in self.edges:
            if len(self.edges[edge]) == 2:
                corners.append(edge)
            elif len(self.edges[edge]) == 3:
                edges.append(edge)
            else:
                interiors.append(edge)

        return corners, edges, interiors

    def grid_orintation(self, c):
        pos = {}
        pos[c] = (0, 0)
        # pos[list(self.edges[c])[0]] = (0, 1)
        # pos[list(self.edges[c])[1]] = (1, 0)
        q = deque()
        q.append(c)
        occupied = {(0, 0)}
        # print(q)

        while q:
            c = q.popleft()
            r, col = pos.get(c)
            # print(r)
            for n in self.edges[c]:
                if n in pos:
                    # print("Already visited:", n)
                    continue
                for nbr in self.edges[n]:
                    if nbr in pos and nbr != c:
                        if pos[nbr] == (r - 1, col + 1):
                            pos[n] = (r, col + 1)
                            break
                        if pos[nbr] == (r + 1, col - 1):
                            pos[n] = (r + 1, col)
                            break
                else:
                    if (r, col + 1) not in occupied:
                        pos[n] = (r, col + 1)
                    else:
                        pos[n] = (r + 1, col)
                q.append(n)
                occupied.add(pos.get(n))

        if len(pos) == len(occupied):
            print("All positions occupied")
        else:
            print("Not all positions occupied")
        return pos

        pass


def part_one(lines: list[str]):
    lightsCon = Graph()

    for line in lines:
        l, r = line.split("-")
        r_split = r.split(",")

        for light in r_split:
            lightsCon.addEdge(l, light)

    # lightsCon.printGraph()

    c, e, i = lightsCon.nodeTypes()
    # print(c)
    l = lightsCon.bfs_multiSource(c)
    # print(l)

    # print(l[0], l[1].get(l[0]))
    return (l[0])
    pass


# Points with known coordinates
x1, y1 = 47, 30
x2, y2 = 29, 59
x3, y3 = 56, 35


def part_two(lines: list[str]):
    grid = Graph()
    for line in lines:
        l, r = line.split("-")
        r_split = r.split(",")

        for light in r_split:
            grid.addEdge(l, light)
    c, e, i = grid.nodeTypes()
    print(c)
    posList = grid.grid_orintation(c[0])
    print(posList.get(c[0]))
    print(posList.get(c[1]))
    print(posList.get(c[2]))
    print(posList.get(c[3]))

    l1 = posList.get("1")
    l2 = posList.get("2")
    if abs(x1 - x2) + abs(y1 - y2) == abs(l1[0] - l2[0]) + abs(l1[1] - l2[1]):
        print("not streched")

    def manhattanDist(d, q):
        D = posList.get(d)
        Q = posList.get(q)

        return abs(D[0] - Q[0]) + abs(D[1] - Q[1])

    dists = []
    for i in range(3):
        dists.append(manhattanDist("2026", str(i + 1)))

    (r1, c1) = posList.get("1")
    (r2, c2) = posList.get("2")
    (r3, c3) = posList.get("3")
    
    # matches = set()
    real_12 = (x2 - x1, y2 - y1)
    real_13 = (x3 - x1, y3 - y1)

    grid_12 = (r2 - r1, c2 - c1)
    grid_13 = (r3 - r1, c3 - c1)

    transforms = [
        lambda dr, dc: (dr, dc),
        lambda dr, dc: (dr, -dc),
        lambda dr, dc: (-dr, dc),
        lambda dr, dc: (-dr, -dc),
        lambda dr, dc: (dc, dr),
        lambda dr, dc: (dc, -dr),
        lambda dr, dc: (-dc, dr),
        lambda dr, dc: (-dc, -dr),
    ]

    rt, ct = posList.get("2026")
    grid_target = (rt - r1, ct - c1)

    for t in transforms:
        if t(*grid_12) == real_12 and t(*grid_13) == real_13:
            dx, dy = t(*grid_target)
            return (x1 + dx, y1 + dy)
          
    # for i in range(-dists[0], dists[0] + 1):
    #     rem = dists[0] - abs(i)
    #     x = x1 + i

    #     for y in (y1 + rem, y1 - rem):
    #         dist_to_p2 = abs(x - x2) + abs(y - y2)
    #         dist_to_p3 = abs(x - x3) + abs(y - y3)

    #         if dist_to_p2 == dists[1] and dist_to_p3 == dists[2]:
    #           matches.add((x, y))
    
    # print(matches)              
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

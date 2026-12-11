from pathlib import Path
from typing import Any


def read_file(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def read_lines(path: str | Path, *, skip_empty: bool = True) -> list[str]:
    lines = read_file(path).splitlines()
    return [line for line in lines if line] if skip_empty else lines


def print_lines(lines: list[str]) -> None:
    for line in lines:
        print(line)


def quicksort(arr: list[Any]) -> list[Any]:
    if len(arr) <= 1:
        return list(arr)

    pivot = arr.pop(0)
    left = []
    right = []

    for item in arr:
        if item <= pivot:
            left.append(item)
        elif item > pivot:
            right.append(item)

    sorted_left = quicksort(left)
    sorted_right = quicksort(right)

    return sorted_left + pivot + sorted_right


def make_grid(lines: list[str]):
    grid = []

    for line in lines:
        l = []
        for char in list(line):
            l.append(char)
        grid.append(l)

    return grid
    pass


def grid_print(grid: list[list[Any]]) -> None:
    for row in grid:
        print(row)
        # print("".join(str(cell) for cell in row))


COLORS = {
    "#": "\033[90m#\033[0m",  # Dim gray walls
    ".": "\033[37m.\033[0m",  # Light dots
    "S": "\033[92mS\033[0m",  # Bright green start
    "E": "\033[91mE\033[0m",  # Bright red end
    "O": "\033[93mO\033[0m",  # Yellow path/visited
}

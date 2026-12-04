from pathlib import Path
from typing import Any, List


def read_file(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")

def read_lines(path: str | Path, *, skip_empty: bool = True) -> list[str]:
    lines = read_file(path).splitlines()
    return [line for line in lines if line] if skip_empty else lines


def print_lines(lines: list[str]) -> None:
    for line in lines:
        print(line)

def quicksort(arr: list[str]): 
    if len(arr) <= 1:
        return arr

    pivot = arr.remove(0)
    left = []
    right = []

    for item in arr:
        if item <= pivot:
            left.append(item)
        else:
            right.append(item)

    sorted_left = quicksort(left)
    sorted_right = quicksort(right)

    sorted_left.append(pivot)
    sorted_left.append(sorted_right)

    return sorted_left


def grid_print(grid: List[List[Any]]) -> None:
    for row in grid:
        print("".join(str(cell) for cell in row))
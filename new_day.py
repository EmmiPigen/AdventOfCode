from datetime import date
from pathlib import Path
import sys

TEMPLATE = '''import sys
from pathlib import Path
from time import time


DIR = Path(__file__).resolve().parent
sys.path.append(str(DIR.parents[1]))

from utils import print_lines, read_lines  # noqa: E402


def part_one(lines: list[str]):
    pass


def part_two(lines: list[str]):
    pass


if __name__ == "__main__":
    lines = read_lines(DIR / "sample.txt")
    # lines = read_lines(DIR / "input.txt")

    ts = time()
    print("Part 1:", part_one(lines))
    print(f"Runtime for Part 1: {(time() - ts) * 1000:.2f} ms")


    # ts = time()
    # print("Part 2:", part_two(lines))
    print(f"Runtime for Part 2: {(time() - ts) * 1000:.2f} ms")
'''


def main() -> None:
    if len(sys.argv) == 2:
        year = date.today().year
        day_arg = sys.argv[1]
    elif len(sys.argv) == 3:
        try:
            year = int(sys.argv[1])
        except ValueError:
            sys.exit(f"Invalid year '{sys.argv[1]}': expected a number (e.g. 2026)")
        if not 2015 <= year <= 2100:
            sys.exit(f"Year must be between 2015 and 2100 (got {year})")
        day_arg = sys.argv[2]
    else:
        sys.exit("Usage: python new_day.py <day>  OR  python new_day.py <year> <day>")

    try:
        day = int(day_arg)
    except ValueError:
        sys.exit(f"Invalid day '{day_arg}': expected a number (1-25)")

    if not 1 <= day <= 25:
        sys.exit(f"Day must be between 1 and 25 (got {day})")

    day_name = f"day{day:02}"
    day_dir = Path(__file__).resolve().parent / str(year) / day_name
    main_path = day_dir / "main.py"

    if main_path.exists() and main_path.stat().st_size > 0:
        sys.exit(f"{year}/{day_name}/main.py already exists and is not empty. Aborting.")

    day_dir.mkdir(parents=True, exist_ok=True)
    main_path.write_text(TEMPLATE, encoding="utf-8")

    for filename in ("sample.txt", "input.txt"):
        path = day_dir / filename
        if not path.exists():
            path.write_text("", encoding="utf-8")

    print(f"Created {year}/{day_name}/ (main.py, sample.txt, input.txt)")
    print(f"Run with: python {year}/{day_name}/main.py")


if __name__ == "__main__":
    main()

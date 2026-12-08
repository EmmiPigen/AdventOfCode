# Advent of Code

Personal solutions for [Advent of Code](https://adventofcode.com/) across Python, TypeScript, and Rust.

## Repository Structure

```text
.
├── utils.py            # Shared Python helpers (read_file, read_lines, print_lines, grid_print, quicksort)
├── new_day.py          # Scaffolding script for new Python days
├── package.json        # Node / TypeScript dependencies
├── tsconfig.json       # TypeScript configuration
├── 2024/
│   ├── day01/          # TypeScript (part1.ts, part2.ts)
│   └── day02-day12/    # Python (main.py)
├── 2025/
│   ├── day01–day02/    # Python
│   └── day03–day12/    # TypeScript
└── 2026/
    ├── Cargo.toml      # Rust crate for days 1–2
    ├── src/
    │   ├── lib.rs      # Shared Rust helpers
    │   └── bin/day01–day02/
    └── day03–day12/    # Python (main.py)
```


## Scaffolding a New Day (Python)

Create a new day folder with starter `main.py`, `sample.txt`, and `input.txt`:

```bash
# Current year
python new_day.py 9

# Specific year
python new_day.py 2024 3
```

## Running Solutions

### Python

Run from the repository root:

```bash
python 2026/day03/main.py
python 2025/day02/part1.py
```

### TypeScript

Install dependencies once, then run from the repository root (Node 24+ runs `.ts` files directly):

```bash
npm install
node 2025/day03/part1.ts
```

### Rust (`2026` Days 1–2)

Run from inside the `2026/` directory:

```bash
cd 2026
cargo run --bin day01
cargo run --bin day02
```

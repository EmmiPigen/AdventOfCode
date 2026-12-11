# Advent of Code - Notes, algorithms, and data structures.

## Standard Tag Glossary

Use these exact tags for consistent searching:

- **Graphs & Grids:** `2D Grid`, `BFS`, `DFS`, `Dijkstra`, `A*`, `Topological Sort`, `Flood Fill`
- **Math & Logic:** `LCM/GCD`, `Modulo`, `Cycle Detection`, `Shoelace`, `Pick's Theorem`, `Linear Algebra`, `Bitwise`, `Intervals`, `Z3 / SMT`
- **Optimization:** `DP`, `Memoization`, `Greedy`, `Sliding Window`, `Two Pointers`, `Backtracking`
- **Data Structures:** `Hash Map`, `Set`, `Priority Queue`, `Trie`, `Union-Find`, `Stack`, `Queue`
- **Parsing:** `Regex`, `State Machine`, `Recursion`
- **Sort & Search:** `Sorting`, `Quick Sort`, `Merge Sort`, `Heap Sort`, `Binary Search`, `Ternary Search`

---

# Puzzle Logs

A chronological log of puzzles solved, with links to source code, key algorithms/data structures used, and notes on implementation for future reference and easy lookups.

## Year 2026

| Day | Puzzle Title                                       | Key Algorithm/Data Structure                           | Runtime                            | Lang   |
| :-- | :------------------------------------------------- | :----------------------------------------------------- | :--------------------------------- | :----- |
| 01  | [Dusty Shed](2026/src/bin/day01/main.rs)           | `Quick Sort`                                           | ...                                | Rust   |
| 02  | [Fulminating Farmland](2026/src/bin/day02/main.rs) | `Modulo`, `Greedy`                                     | ...                                | Rust   |
| 03  | [Foggy Forest](2026/day03/main.py)                 | `2D Grid`, `Set`                                       | _P1:_ 56.52 ms <br>_P2:_ 109.72 ms | Python |
| 04  | [Day 04](2026/day04/main.py)                       | `Set`, `Cycle Detection`                               | _P1:_ 5.52 ms <br>_P2:_ 161.77 ms  | Python |
| 05  | [Day 05](2026/day05/main.py)                       | `DFS`, `Stack`, `Set`, `State Machine`                 | _P1:_ 0.21 ms <br>_P2:_ 0.15 ms    | Python |
| 06  | [Day 06](2026/day06/main.py)                       | `BFS`, `Queue`, `2D Grid`, `Hash Map`                  | _P1:_ 1.81 ms <br>_P2:_ 2.88 ms    | Python |
| 07  | [Day 07](2026/day07/main.py)                       | `Regex`, `Hash Map`, `Linear Algebra`, `Z3 / SMT`      | _P1:_ 2.45 ms <br>_P2:_ 157.33 ms  | Python |
| 08  | [Day 08](2026/day08/main.py)                       | `Recursion`                                            | _P1:_ 0.28 ms <br>_P2:_ 0.18 ms    | Python |
| 09  | [Day 09](2026/day09/main.py)                       | `2D Grid`, `Backtracking`, `Recursion`, `Queue`, `Set` | _P1:_ 45.91 ms <br>_P2:_ 373.54 ms | Python |
| 10  | [Day 10](2026/day10/main.py)                       | `2D Grid`, `A*`, `BFS`, `Queue`, `Hash Map`            | _P1:_ 3.88 ms <br>_P2:_ 1055.57 ms | Python |
| 11  | [Day 11](2026/day11/main.py)                       | `Regex`, `State Machine`, `Intervals`, `DFS`           | _P1:_ 0.75 ms<br>_P2:_ 172.75 ms   | Python |

### Notes

- **Day 1:** Originally implemented in Rust before switching to Python later on in this year; sorts IDs and counts frequencies to get top/bottom 3.
- **Day 2:** Last Rust solution before switching to Python; tracks cyclic distance along `roygbv` (Part 2 sorts characters by custom key order `rvbgyo` first).
- **Day 3:** First Python solution; finds axis-aligned (Part 1) and rotated (Part 2) squares from `#` coordinates using perpendicular offsets and `O(1)` set lookups.
- **Day 4:** Finds smallest valid repeating period via strided slicing (`items[i::splits]`) and `all()` with `?` wildcards; Part 2 concatenates all lines.
- **Day 5:** Iterative DFS over calculator instruction states (depth-limited to 3 clicks in Part 1, max 4-digit width in Part 2).
- **Day 6:** Reconstructs a grid from graph node degrees; multi-source BFS finds the center (Part 1), and BFS layout + 8 dihedral symmetries align anchors (Part 2).
- **Day 7:** Part 1 parses relations with regex and resolves iteratively; Part 2 solves the linear coordinate system with Z3 after attempting Gaussian elimination.
- **Day 8:** Part 1 simulates reversed-slice string growth directly; Part 2 traces indices at offset `10^14` backward recursively using triangular-number arithmetic.
- **Day 9:** Pipe-loop solver; Part 1 uses deterministic neighbor deduction, Part 2 adds constraint propagation, premature-loop checks, and MRV backtracking.
- **Day 10:** Part 1 isolates robot areas and runs A* with Manhattan distance; Part 2 precomputes shelter distances via BFS and runs bucketed A* for simultaneous moves.
- **Day 11:** Part 1 simulates forward accumulator instructions; Part 2 reverses the program and propagates merged integer intervals backward instead of reverse DFS.

## Year 2025

Started with python but switched to typescript as a way to learn the language, which I was expexcting to use for my bachelor project the next year. Was also my first year doing AoC and I was not good at it, got a lot of help on which algorithms or data structures to use from the subreddit and AI though most of the solutions are my own.

| Day | Puzzle Title         | Key Algorithm/Data Structure | Runtime | Lang       |
| :-- | :------------------- | :--------------------------- | :------ | :--------- |
| 01  | [Day 01](2025/day01) |                              | ...     | Python     |
| 02  | [Day 02](2025/day02) |                              | ...     | Python     |
| 03  | [Day 03](2025/day03) |                              | ...     | TypeScript |
| 04  | [Day 04](2025/day04) |                              | ...     | TypeScript |
| 05  | [Day 05](2025/day05) |                              | ...     | TypeScript |
| 06  | [Day 06](2025/day06) |                              | ...     | TypeScript |
| 07  | [Day 07](2025/day07) |                              | ...     | TypeScript |
| 08  | [Day 08](2025/day08) |                              | ...     | TypeScript |
| 09  | [Day 09](2025/day09) |                              | ...     | TypeScript |
| 10  | [Day 10](2025/day10) |                              | ...     | TypeScript |
| 11  | [Day 11](2025/day11) |                              | ...     | TypeScript |
| 12  | [Day 12](2025/day12) |                              | ...     | TypeScript |

## Year 2024

Working my way though the previous years of AoC, doing the puzzles and learning new algorithms and data structures along the way. Did the first day after finishing last year's AoC, before getting budy with christmas and exams.

| Day | Puzzle Title                            | Key Algorithm/Data Structure | Runtime                           | Lang       |
| :-- | :-------------------------------------- | :--------------------------- | :-------------------------------- | :--------- |
| 01  | [Historian Hysteria](2024/day01)        | `Sorting`                    | ...                               | TypeScript |
| 02  | [Red-Nosed Reports](2024/day02/main.py) | `Recursion`                  | _P1:_ 0.85 ms <br>_P2:_ 1.2622 ms | Python     |
| 03  | [Mull It Over](2024/day03/main.py)      | `Regex`                      | _P1:_ 0.76 ms <br>_P2:_ 0.58 ms   | Python     |
| 04  | [Day 04](2024/day04/main.py)            |                              | _P1:_ <br>_P2:_                   | Python     |

<!-- | 05| [Day 05](2024/day05/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 06| [Day 06](2024/day06/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 07| [Day 07](2024/day07/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 08| [Day 08](2024/day08/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 09| [Day 09](2024/day09/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 10| [Day 10](2024/day10/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 11| [Day 11](2024/day11/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 12| [Day 12](2024/day12/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 13| [Day 13](2024/day13/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 14| [Day 14](2024/day14/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 15| [Day 15](2024/day15/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 16| [Day 16](2024/day16/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 17| [Day 17](2024/day17/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 18| [Day 18](2024/day18/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 19| [Day 19](2024/day19/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 20| [Day 20](2024/day20/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 21| [Day 21](2024/day21/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 22| [Day 22](2024/day22/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 23| [Day 23](2024/day23/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 24| [Day 24](2024/day24/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->
<!-- | 25| [Day 25](2024/day25/main.py) |                     | _P1:_ <br>_P2:_ | Python | -->

### Notes:

- **Day 1:** Part 1 sorts both columns (`toSorted()`) and sums distances, Part 2 counts matches via nested loops.
- **Day 2:** Part 1 validates monotonic reports with adjacent step differences of 1–3; Part 2 adds one-removal fault tolerance ("Problem Dampener") by recursively retrying with candidate offending levels removed on the first violation.

<!-- | Day | Puzzle Title             | Key Algorithm/Data Structure | Runtime         | Lang | -->
<!-- | :-- | :----------------------- | :--------------------------- | :-------------- | :--- | -->
<!-- | 01  | [Day 01](20/day01/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 02  | [Day 02](20/day02/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 03  | [Day 03](20/day03/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 04  | [Day 04](20/day04/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 05  | [Day 05](20/day05/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 06  | [Day 06](20/day06/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 07  | [Day 07](20/day07/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 08  | [Day 08](20/day08/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 09  | [Day 09](20/day09/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 10  | [Day 10](20/day10/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 11  | [Day 11](20/day11/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 12  | [Day 12](20/day12/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 13  | [Day 13](20/day13/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 14  | [Day 14](20/day14/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 15  | [Day 15](20/day15/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 16  | [Day 16](20/day16/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 17  | [Day 17](20/day17/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 18  | [Day 18](20/day18/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 19  | [Day 19](20/day19/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 20  | [Day 20](20/day20/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 21  | [Day 21](20/day21/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 22  | [Day 22](20/day22/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 23  | [Day 23](20/day23/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 24  | [Day 24](20/day24/main.) |                              | _P1:_ <br>_P2:_ |      | -->
<!-- | 25  | [Day 25](20/day25/main.) |                              | _P1:_ <br>_P2:_ |      | -->

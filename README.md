# Advent of Code 2026

My Python solutions for [Advent of Code 2026](https://adventofcode.com/2026).
One folder per day, following my previous Advent of Code repositories.

## Getting started

Python 3.12 or newer is all you need. No packages to install.

1. Open a terminal in this repository.
2. Save your personal day-one input as `Day 1/input.txt`.
3. Implement `part1(data)` and `part2(data)` in `Day 1/solution.py`.
4. Run:

```console
python run.py 1
python run.py 1 --part 1
python run.py 1 --part 2 --input "Day 1/example.txt"
```

Repeat with the relevant day number. On Windows, `py` can replace `python`.
Default input paths are relative to the repository; a custom `--input` path is
relative to your current terminal directory. Input whitespace is preserved.
Each part receives the raw input string and returns an answer.
The runner prints the answer and elapsed time for each part.

Templates are deliberately unfinished: implement the puzzles yourself.
Exit codes: `0` = selected parts finished, `1` = input cannot be read,
`2` = invalid arguments or at least one selected part is unfinished.
Solution errors produce a traceback to help debugging.

## Progress

Mark completed parts with a star after Advent of Code accepts your answer.
All entries begin unfinished; the presence of a template is not a solved puzzle.

| Day | Code | Part 1 | Part 2 |
| --- | --- | --- | --- |
| [1](https://adventofcode.com/2026/day/1) | [solution](Day%201/solution.py) | — | — |
| [2](https://adventofcode.com/2026/day/2) | [solution](Day%202/solution.py) | — | — |
| [3](https://adventofcode.com/2026/day/3) | [solution](Day%203/solution.py) | — | — |
| [4](https://adventofcode.com/2026/day/4) | [solution](Day%204/solution.py) | — | — |
| [5](https://adventofcode.com/2026/day/5) | [solution](Day%205/solution.py) | — | — |
| [6](https://adventofcode.com/2026/day/6) | [solution](Day%206/solution.py) | — | — |
| [7](https://adventofcode.com/2026/day/7) | [solution](Day%207/solution.py) | — | — |
| [8](https://adventofcode.com/2026/day/8) | [solution](Day%208/solution.py) | — | — |
| [9](https://adventofcode.com/2026/day/9) | [solution](Day%209/solution.py) | — | — |
| [10](https://adventofcode.com/2026/day/10) | [solution](Day%2010/solution.py) | — | — |
| [11](https://adventofcode.com/2026/day/11) | [solution](Day%2011/solution.py) | — | — |
| [12](https://adventofcode.com/2026/day/12) | [solution](Day%2012/solution.py) | — | — |

## Checks

```console
python -m unittest discover -s tests -v
python -m compileall -q .
```

GitHub Actions runs these checks on pushes and pull requests using Python 3.12
and 3.13. The included tests check the runner with synthetic data. Add your own
solution tests under `tests/` as you work through the puzzles.

## Puzzle data

Keep puzzle descriptions, inputs, and copied examples out of this repository.
Link to the original puzzle instead. Personal `input*.txt` and `example*.txt`
files, an `inputs/` folder, and common session/credential files are ignored.
Never commit a session cookie. See the [Advent of Code copying policy](https://adventofcode.com/2026/about#faq_copying).
There is no automatic downloading or answer submission.

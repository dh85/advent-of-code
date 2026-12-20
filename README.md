# Advent of Code

Python solutions to the Advent of Code puzzles, organised by year. Solutions use
the standard library and target Python 3.14.

## Setup

Install Python 3.14 and [uv](https://docs.astral.sh/uv/). The existing
`mise.toml` declares the Python version.

```sh
mise install
uv sync --locked
```

## Run solutions

```sh
uv run python run.py 2019 18
uv run python run.py 2019 18 --part 2
uv run python run.py 2019 --all
uv run python run.py --all
uv run python run.py 2019 18 --example
uv run python run.py 2019 18 --input /path/to/example.txt
uv run python run.py 2019 18 --benchmark
```

The runner discovers nonempty day scripts and reports elapsed execution time.
Benchmark mode also shows individual part timings or a shared simulation
timing, measured using `perf_counter_ns`. Example mode uses a bundled example for each available selected part. Some
puzzles require different example data for each part.

Scripts also work directly from any working directory.

```sh
uv run python 2019/day18.py
```

Personal puzzle inputs belong next to their solutions as `dayNN.txt`. They
are excluded from version control. Input readers preserve whitespace, and
individual solutions parse their own input.

## Solution conventions

Expose `part1(data: str)` and, where available, `part2(data: str)` when
each part can be calculated independently. For puzzles that naturally produce
both answers together, use `solve(data: str)` returning a pair. A few older
helpers named `solve` accept parsed input, so their text entry point is
`solve_input`. The main guard loads the adjacent input file and prints the
answers. Importing a solution does not execute it.

Year-specific interpreters live alongside their puzzles. The 2018 Elfcode
interpreter provides the shared opcode implementation and bound-program parser.
The 2019 Intcode machine supports resumable execution, sparse memory and
explicit output, input-waiting and halted events.

## Testing and tooling

```sh
uv run ruff check .
uv run ruff format --check .
uv run basedpyright
uv run pytest
uv run pytest --local tests/test_regression.py
```

The normal suite covers example inputs, import safety, interpreters and
property-based tests. GitHub Actions runs the public suite without personal
inputs. To add personal answer regressions, create the ignored
`answers.local.toml` file using accepted answers for your inputs.

```toml
["2019.day22"]
part1 = "1234"
part2 = "5678"
```

These numbers are placeholders. Multiline answers can use TOML multiline
strings. Local regression comparisons preserve rendered whitespace.

## Progress

| Year | Solution scripts | Total days |
| --- | ---: | ---: |
| 2015 | 25 | 25 |
| 2016 | 25 | 25 |
| 2017 | 25 | 25 |
| 2018 | 25 | 25 |
| 2019 | 25 | 25 |
| 2020 | 0 | 25 |
| 2026 | 12 | 12 |

The table counts nonempty scripts, including days with one puzzle answer.

## Algorithm assumptions

Several specialised solutions rely on the structure of their puzzle inputs.

- 2018 day 19 identifies the divisor-testing loop before evaluating its
  mathematical equivalent.
- 2019 day 16 uses a suffix FFT optimisation that checks whether the message
  offset lies in the second half of the repeated signal.
- 2019 day 17 traces the scaffold using a route structure compatible with the
  greedy traversal and routine compression.
- 2019 day 19's beam search assumes the left edge is monotonic and that checking
  opposite corners is sufficient for finding a square.
- 2019 day 20's recursive maze search assumes a reachable exit.
- 2019 day 23's network scheduler relies on cooperative execution: a machine
  that has no queued input and requests input again after receiving -1 is idle,
  provided that no pending packet or output remains.

## Performance baseline

A full local run on 20 December 2026 (Python 3.14.5, arm64) executed all 137
solutions in approximately 61.7 seconds of measured puzzle execution time.
The five most expensive solutions were:

| Puzzle | Total |
| --- | ---: |
| 2017 day 15 | 10.62 s |
| 2016 day 14 | 10.12 s |
| 2016 day 5 | 6.41 s |
| 2015 day 20 | 3.78 s |
| 2016 day 12 | 2.66 s |

Timings depend on the machine and personal inputs. Run
`uv run python run.py --all --benchmark` to establish a fresh baseline.

Profiling the two slowest puzzles showed that 2017 day 15 spends almost all
its time in the generator comparison loops, while 2016 day 14 spends almost
all its time generating stretched MD5 hashes. Both are dominated by the
puzzle computations rather than repository infrastructure.

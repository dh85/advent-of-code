"""Run Advent of Code solutions from any working directory."""

import argparse
from pathlib import Path
from time import perf_counter_ns

from common.puzzles import execute, input_path, load, puzzles


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int, nargs="?")
    parser.add_argument("day", type=int, nargs="?")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--part", type=int, choices=(1, 2))
    parser.add_argument("--example", action="store_true", help="Use a bundled example")
    parser.add_argument("--input", type=Path, help="Use a custom input file")
    parser.add_argument("--benchmark", action="store_true", help="Show part timings")
    args = parser.parse_args()
    if args.all:
        if args.day is not None or args.input or args.example:
            parser.error("--all accepts only an optional year and part")
        selected = [p for p in puzzles() if args.year in (None, p[0])]
    elif args.year is not None and args.day is not None:
        selected = [(args.year, args.day)]
    else:
        parser.error("Supply a year and day, or --all")
    if args.example and args.input:
        parser.error("--example and --input are mutually exclusive")
    if not selected:
        parser.error("No solutions found")

    failed = False
    timings: list[tuple[int, int, float]] = []
    for year, day in selected:
        print(f"Advent of Code {year} — Day {day:02}")
        try:
            module = load(year, day)
            if args.example:
                from common.examples import EXAMPLES

                examples = {}
                for example_year, example_day, number, data, _ in EXAMPLES:
                    if (example_year, example_day) == (year, day) and args.part in (
                        None,
                        number,
                    ):
                        examples.setdefault(number, data)
                if not examples:
                    raise ValueError("No bundled example for this selection")
                start = perf_counter_ns()
                if set(examples) == {1, 2} and examples[1] == examples[2]:
                    results = execute(module, examples[1])
                else:
                    results = [
                        result
                        for number, data in sorted(examples.items())
                        for result in execute(module, data, number)
                    ]
            else:
                data = (args.input or input_path(year, day)).read_text()
                start = perf_counter_ns()
                results = execute(module, data, args.part)
            elapsed = perf_counter_ns() - start
            timings.append((year, day, elapsed / 1e6))
            for number, answer, duration in results:
                print(f"Part {number}: {answer}")
                if args.benchmark and duration is not None:
                    label = (
                        "Shared solve"
                        if not hasattr(module, "part1")
                        else f"Part {number}"
                    )
                    print(f"  {label}: {duration / 1e6:.3f} ms")
            print(f"Execution time: {elapsed / 1e6:.3f} ms\n")
        except Exception as error:
            print(f"Error: {error}\n")
            failed = True
    if args.benchmark and args.all and timings:
        print(f"{'Year':>4} {'Day':>3} {'Total (ms)':>12}")
        for year, day, elapsed_ms in timings:
            print(f"{year:>4} {day:>3} {elapsed_ms:>12.3f}")
        print(f"Total: {sum(row[2] for row in timings):.3f} ms")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())

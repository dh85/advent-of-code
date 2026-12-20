"""Discover and execute solutions using their input-driven entry points."""

import importlib
from pathlib import Path
from time import perf_counter_ns
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]
type Puzzle = tuple[int, int]
type Answer = int | float | str | None


def puzzles() -> list[Puzzle]:
    return sorted(
        (int(path.parent.name), int(path.stem[3:]))
        for path in ROOT.glob("[0-9][0-9][0-9][0-9]/day[0-9][0-9].py")
        if path.read_text().strip()
    )


def load(year: int, day: int) -> ModuleType:
    path = ROOT / str(year) / f"day{day:02}.py"
    if not path.is_file() or not path.read_text().strip():
        raise ValueError(f"No solution for {year} day {day:02}")
    return importlib.import_module(f"{year}.day{day:02}")


def input_path(year: int, day: int) -> Path:
    return ROOT / str(year) / f"day{day:02}.txt"


def execute(
    module: ModuleType, data: str, part: int | None = None
) -> list[tuple[int, Answer, int | None]]:
    """Return part, answer and elapsed nanoseconds (shared time for a joint solve)."""
    if hasattr(module, "part1"):
        results = []
        for number in (1, 2):
            function = getattr(module, f"part{number}", None)
            if function is not None and part in (None, number):
                start = perf_counter_ns()
                answer = function(data)
                results.append((number, answer, perf_counter_ns() - start))
        if not results:
            raise ValueError(f"Part {part} is unavailable")
        return results

    solve = getattr(module, "solve_input", None) or module.solve
    start = perf_counter_ns()
    answers = solve(data)
    elapsed = perf_counter_ns() - start
    return [
        (number, answer, elapsed if number == 1 or part == 2 else None)
        for number, answer in enumerate(answers, 1)
        if part in (None, number)
    ]

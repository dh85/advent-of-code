from itertools import count
from pathlib import Path


def severity(layers: dict[int, int], delay: int = 0) -> int:
    return sum(
        depth * span
        for depth, span in layers.items()
        if span == 1 or (depth + delay) % (2 * (span - 1)) == 0
    )


def safe_delay(layers: dict[int, int]) -> int:
    if 1 in layers.values():
        raise ValueError("No safe delay exists")

    constraints = sorted(
        {(2 * (span - 1), -depth % (2 * (span - 1))) for depth, span in layers.items()}
    )

    for delay in count():
        for period, forbidden in constraints:
            if delay % period == forbidden:
                break
        else:
            return delay

    raise RuntimeError("No safe delay found")


def part1(data: str) -> int:
    layers: dict[int, int] = {}

    for line in data.splitlines():
        depth, span = map(int, line.split(": "))
        layers[depth] = span

    return severity(layers)


def part2(data: str) -> int:
    layers: dict[int, int] = {}

    for line in data.splitlines():
        depth, span = map(int, line.split(": "))
        layers[depth] = span

    return safe_delay(layers)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

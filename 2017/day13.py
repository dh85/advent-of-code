from itertools import count
from pathlib import Path

layers: dict[int, int] = {}

for line in Path("day13.txt").read_text().splitlines():
    depth, span = map(int, line.split(": "))
    layers[depth] = span


def severity(layers: dict[int, int], delay: int = 0) -> int:
    return sum(
        depth * span
        for depth, span in layers.items()
        if span == 1 or (depth + delay) % (2 * (span - 1)) == 0
    )


def safe_delay(layers: dict[int, int]) -> int:
    if 1 in layers.values():
        raise ValueError("No safe delay exists")

    constraints = sorted({
        (2 * (span - 1), -depth % (2 * (span - 1)))
        for depth, span in layers.items()
    })

    for delay in count():
        for period, forbidden in constraints:
            if delay % period == forbidden:
                break
        else:
            return delay

    raise RuntimeError("No safe delay found")


# Part 1
print(severity(layers))

# Part 2
print(safe_delay(layers))

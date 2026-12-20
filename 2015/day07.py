from functools import cache
from pathlib import Path

MASK = 0xFFFF

circuit: dict[str, list[str]] = {}

for line in Path("day07.txt").read_text().splitlines():
    expression, wire = line.split(" -> ")
    circuit[wire] = expression.split()


@cache
def signal(wire: str) -> int:
    if wire.isdecimal():
        return int(wire) & MASK

    match circuit[wire]:
        case [value]:
            result = signal(value)

        case ["NOT", value]:
            result = ~signal(value)

        case [left, "AND", right]:
            result = signal(left) & signal(right)

        case [left, "OR", right]:
            result = signal(left) | signal(right)

        case [left, "LSHIFT", right]:
            result = signal(left) << signal(right)

        case [left, "RSHIFT", right]:
            result = signal(left) >> signal(right)

        case _:
            raise ValueError(f"Invalid instruction for wire {wire}")

    return result & MASK


# Part 1
part1 = signal("a")
print(part1)

# Part 2
circuit["b"] = [str(part1)]
signal.cache_clear()
print(signal("a"))

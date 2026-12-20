from functools import cache
from pathlib import Path

MASK = 0xFFFF


def solve(data: str) -> tuple[int, int]:
    circuit: dict[str, list[str]] = {}

    for line in data.splitlines():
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

    part1 = signal("a")

    answer1 = part1

    circuit["b"] = [str(part1)]

    signal.cache_clear()

    return answer1, signal("a")


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

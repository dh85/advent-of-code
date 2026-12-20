from pathlib import Path


def react(polymer: str) -> str:
    stack: list[str] = []

    for unit in polymer:
        if stack and stack[-1] == unit.swapcase():
            stack.pop()
        else:
            stack.append(unit)

    return "".join(stack)


def shortest_polymer(polymer: str) -> int:
    reduced = react(polymer)

    return min(
        len(react(reduced.replace(unit, "").replace(unit.upper(), "")))
        for unit in set(polymer.lower())
    )


def part1(data: str) -> int:
    polymer = data.strip()

    reduced = react(polymer)

    return len(reduced)


def part2(data: str) -> int:
    polymer = data.strip()

    return shortest_polymer(polymer)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

from pathlib import Path


def spinlock(steps: int, insertions: int = 2017) -> int:
    buffer = [0]
    position = 0

    for value in range(1, insertions + 1):
        position = (position + steps) % len(buffer) + 1
        buffer.insert(position, value)

    return buffer[(position + 1) % len(buffer)]


def value_after_zero(steps: int, insertions: int = 50_000_000) -> int:
    position = 0
    result = 0

    for value in range(1, insertions + 1):
        position = (position + steps) % value + 1

        if position == 1:
            result = value

    return result


def part1(data: str) -> int:
    steps = int(data)

    return spinlock(steps)


def part2(data: str) -> int:
    steps = int(data)

    return value_after_zero(steps)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

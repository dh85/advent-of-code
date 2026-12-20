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


steps = int(Path("day17.txt").read_text())

# Part 1
print(spinlock(steps))

# Part 2
print(value_after_zero(steps))

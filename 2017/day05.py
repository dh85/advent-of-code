from pathlib import Path


def escape(offsets: list[int], part2: bool = False) -> int:
    offsets = offsets.copy()
    position = 0
    steps = 0
    size = len(offsets)

    while 0 <= position < size:
        jump = offsets[position]
        offsets[position] += -1 if part2 and jump >= 3 else 1
        position += jump
        steps += 1

    return steps


def part1(data: str) -> int:
    offsets = list(map(int, data.split()))

    return escape(offsets)


def part2(data: str) -> int:
    offsets = list(map(int, data.split()))

    return escape(offsets, part2=True)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

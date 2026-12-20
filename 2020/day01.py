from pathlib import Path


def part1(data: str) -> int:
    seen: set[int] = set()

    for entry in map(int, data.split()):
        complement = 2020 - entry
        if complement in seen:
            return entry * complement
        seen.add(entry)

    raise ValueError("No two entries sum to 2020")


def part2(data: str) -> int:
    entries = list(map(int, data.split()))

    for index, first in enumerate(entries):
        seen: set[int] = set()
        for second in entries[index + 1 :]:
            complement = 2020 - first - second
            if complement in seen:
                return first * second * complement
            seen.add(second)

    raise ValueError("No three entries sum to 2020")


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

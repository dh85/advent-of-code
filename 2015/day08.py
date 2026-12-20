from ast import literal_eval
from pathlib import Path


def part1(data: str) -> int:
    strings = data.splitlines()

    return sum(len(text) - len(literal_eval(text)) for text in strings)


def part2(data: str) -> int:
    strings = data.splitlines()

    return sum(2 + text.count('"') + text.count("\\") for text in strings)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

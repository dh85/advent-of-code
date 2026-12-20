import re
from pathlib import Path

INITIAL = 20151125

MULTIPLIER = 252533

MODULUS = 33554393


def code_at(row: int, column: int) -> int:
    diagonal = row + column - 2
    index = diagonal * (diagonal + 1) // 2 + column - 1

    return INITIAL * pow(MULTIPLIER, index, MODULUS) % MODULUS


def part1(data: str) -> int:
    text = data

    match = re.search(r"row (\d+), column (\d+)", text)

    if match is None:
        raise ValueError("Could not find row and column")

    row, column = map(int, match.groups())

    return code_at(row, column)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")

import re
from pathlib import Path

INITIAL = 20151125
MULTIPLIER = 252533
MODULUS = 33554393


def code_at(row: int, column: int) -> int:
    diagonal = row + column - 2
    index = diagonal * (diagonal + 1) // 2 + column - 1

    return INITIAL * pow(MULTIPLIER, index, MODULUS) % MODULUS


text = Path("day25.txt").read_text()

match = re.search(r"row (\d+), column (\d+)", text)

if match is None:
    raise ValueError("Could not find row and column")

row, column = map(int, match.groups())

# Part 1
print(code_at(row, column))

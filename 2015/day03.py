from pathlib import Path

DIRECTIONS = {
    "^": 1j,
    "v": -1j,
    ">": 1,
    "<": -1,
}


def count_houses(instructions: str, santas: int = 1) -> int:
    positions = [0j] * santas
    visited = {0j}

    for i, instruction in enumerate(instructions):
        santa = i % santas

        positions[santa] += DIRECTIONS[instruction]
        visited.add(positions[santa])

    return len(visited)


instructions = Path("day03.txt").read_text().strip()

# Part 1
print(count_houses(instructions))

# Part 2
print(count_houses(instructions, santas=2))

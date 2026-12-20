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


def part1(data: str) -> int:
    instructions = data.strip()

    return count_houses(instructions)


def part2(data: str) -> int:
    instructions = data.strip()

    return count_houses(instructions, santas=2)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

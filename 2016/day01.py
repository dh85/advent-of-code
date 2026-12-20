from pathlib import Path


def distance(position: complex) -> int:
    return int(abs(position.real) + abs(position.imag))


def solve(data: str) -> tuple[int, int | None]:
    instructions = data.strip().split(", ")

    position = 0j
    direction = 1j
    visited = {position}
    first_revisit: complex | None = None

    for instruction in instructions:
        direction *= 1j if instruction[0] == "L" else -1j
        blocks = int(instruction[1:])

        for _ in range(blocks):
            position += direction

            if first_revisit is None:
                if position in visited:
                    first_revisit = position
                else:
                    visited.add(position)

    return distance(position), distance(
        first_revisit
    ) if first_revisit is not None else None


if __name__ == "__main__":
    answer1, answer2 = solve(Path(__file__).with_suffix(".txt").read_text())
    print(f"Part 1: {answer1}")
    if answer2 is not None:
        print(f"Part 2: {answer2}")

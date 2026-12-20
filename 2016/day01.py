from pathlib import Path


def distance(position: complex) -> int:
    return int(abs(position.real) + abs(position.imag))


instructions = Path("day01.txt").read_text().strip().split(", ")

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

# Part 1
print(distance(position))

# Part 2
if first_revisit is not None:
    print(distance(first_revisit))

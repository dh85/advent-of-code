from pathlib import Path

CLEAN = 0
WEAKENED = 1
INFECTED = 2
FLAGGED = 3

TURNS = (-1j, 1, 1j, -1)


def parse_grid(data: str) -> set[complex]:
    rows = data.splitlines()
    centre = len(rows) // 2

    return {
        complex(x - centre, y - centre)
        for y, row in enumerate(rows)
        for x, char in enumerate(row)
        if char == "#"
    }


def simulate(infected: set[complex], bursts: int = 10_000) -> int:
    infected = infected.copy()
    position = 0j
    direction = -1j
    infections = 0

    for _ in range(bursts):
        if position in infected:
            direction *= 1j
            infected.remove(position)
        else:
            direction *= -1j
            infected.add(position)
            infections += 1

        position += direction

    return infections


def simulate_evolved(
    infected: set[complex],
    bursts: int = 10_000_000,
) -> int:
    nodes: dict[complex, int] = {
        position: INFECTED for position in infected
    }

    position = 0j
    direction = -1j
    infections = 0

    for _ in range(bursts):
        state = nodes.get(position, CLEAN)

        direction *= TURNS[state]
        new_state = (state + 1) % 4

        if new_state == CLEAN:
            del nodes[position]
        else:
            nodes[position] = new_state

        if new_state == INFECTED:
            infections += 1

        position += direction

    return infections


infected = parse_grid(Path("day22.txt").read_text())

# Part 1
print(simulate(infected))

# Part 2
print(simulate_evolved(infected))

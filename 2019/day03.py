from pathlib import Path

type Position = tuple[int, int]

DIRECTIONS = {
    "U": (0, 1),
    "D": (0, -1),
    "L": (-1, 0),
    "R": (1, 0),
}


def trace_wire(path: str) -> dict[Position, int]:
    x, y = 0, 0
    steps = 0

    visited: dict[Position, int] = {}

    for instruction in path.split(","):
        direction = instruction[0]
        distance = int(instruction[1:])

        dx, dy = DIRECTIONS[direction]

        for _ in range(distance):
            x += dx
            y += dy
            steps += 1

            visited.setdefault((x, y), steps)

    return visited


def closest_intersection(
    wire1: dict[Position, int],
    wire2: dict[Position, int],
) -> int:
    intersections = wire1.keys() & wire2.keys()
    intersections.discard((0, 0))

    return min(abs(x) + abs(y) for x, y in intersections)

def fewest_combined_steps(
    wire1: dict[Position, int],
    wire2: dict[Position, int],
) -> int:
    intersections = wire1.keys() & wire2.keys()
    intersections.discard((0, 0))

    return min(
        wire1[position] + wire2[position]
        for position in intersections
    )


path1, path2 = Path("day03.txt").read_text().strip().splitlines()

wire1 = trace_wire(path1)
wire2 = trace_wire(path2)

# Part 1
print(closest_intersection(wire1, wire2))

# Part 2
print(fewest_combined_steps(wire1, wire2))

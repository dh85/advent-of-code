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

    return min(wire1[position] + wire2[position] for position in intersections)


def part1(data: str) -> int:
    path1, path2 = data.strip().splitlines()

    wire1 = trace_wire(path1)

    wire2 = trace_wire(path2)

    return closest_intersection(wire1, wire2)


def part2(data: str) -> int:
    path1, path2 = data.strip().splitlines()

    wire1 = trace_wire(path1)

    wire2 = trace_wire(path2)

    return fewest_combined_steps(wire1, wire2)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

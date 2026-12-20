from collections import deque
from pathlib import Path

if __package__:
    from .intcode import Intcode, parse_program
else:
    from intcode import Intcode, parse_program

type Position = tuple[int, int]

type Area = dict[Position, int]

WALL = 0

OPEN = 1

OXYGEN = 2

DIRECTIONS: dict[int, Position] = {
    1: (0, -1),  # North
    2: (0, 1),  # South
    3: (-1, 0),  # West
    4: (1, 0),  # East
}

REVERSE = {
    1: 2,
    2: 1,
    3: 4,
    4: 3,
}


def move(computer: Intcode, command: int) -> int:
    computer.inputs.append(command)
    status = computer.run_until_output()

    if status not in (WALL, OPEN, OXYGEN):
        raise ValueError(f"Unexpected droid status: {status}")

    return status


def explore(program: list[int]) -> tuple[Area, Position]:
    computer = Intcode(program)

    origin = (0, 0)
    area: Area = {origin: OPEN}
    oxygen: Position | None = None

    stack: list[tuple[Position, int]] = [(origin, 0)]

    while stack:
        (x, y), backtrack = stack[-1]

        for command, (dx, dy) in DIRECTIONS.items():
            neighbour = (x + dx, y + dy)

            if neighbour in area:
                continue

            status = move(computer, command)
            area[neighbour] = status

            if status == WALL:
                continue

            if status == OXYGEN:
                oxygen = neighbour

            stack.append((neighbour, REVERSE[command]))
            break

        else:
            stack.pop()

            if backtrack and move(computer, backtrack) == WALL:
                raise RuntimeError("Backtracking failed")

    if oxygen is None:
        raise ValueError("Oxygen system not found")

    return area, oxygen


def shortest_distances(
    area: Area,
    start: Position,
) -> dict[Position, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        x, y = queue.popleft()

        for dx, dy in DIRECTIONS.values():
            neighbour = (x + dx, y + dy)

            if area.get(neighbour, WALL) == WALL:
                continue

            if neighbour in distances:
                continue

            distances[neighbour] = distances[(x, y)] + 1
            queue.append(neighbour)

    return distances


def solve(data: str) -> tuple[int, int]:
    program = parse_program(data)

    area, oxygen = explore(program)

    distances = shortest_distances(area, (0, 0))

    answer1 = distances[oxygen]

    oxygen_distances = shortest_distances(area, oxygen)

    return answer1, max(oxygen_distances.values())


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

from heapq import heappop, heappush
from pathlib import Path

type Position = tuple[int, int]
type State = tuple[int, int, int]

NEITHER = 0
TORCH = 1
CLIMBING = 2

TOOLS = (NEITHER, TORCH, CLIMBING)
DIRECTIONS = [(0, -1), (0, 1), (-1, 0), (1, 0)]


class Cave:
    def __init__(self, depth: int, target: Position) -> None:
        self.depth = depth
        self.target = target

        self.erosion = [[depth % 20183]]
        self.width = 1
        self.height = 1

    def ensure(self, x: int, y: int) -> None:
        if x < self.width and y < self.height:
            return

        old_width = self.width
        old_height = self.height

        width = (
            max(x + 1, old_width * 2)
            if x >= old_width
            else old_width
        )

        height = (
            max(y + 1, old_height * 2)
            if y >= old_height
            else old_height
        )

        for row in self.erosion:
            row.extend([0] * (width - old_width))

        self.erosion.extend(
            [[0] * width for _ in range(height - old_height)]
        )

        for cy in range(height):
            start = old_width if cy < old_height else 0

            for cx in range(start, width):
                if (cx, cy) == self.target:
                    geologic_index = 0
                elif cy == 0:
                    geologic_index = cx * 16807
                elif cx == 0:
                    geologic_index = cy * 48271
                else:
                    geologic_index = (
                        self.erosion[cy][cx - 1]
                        * self.erosion[cy - 1][cx]
                    )

                self.erosion[cy][cx] = (
                    geologic_index + self.depth
                ) % 20183

        self.width = width
        self.height = height

    def region(self, x: int, y: int) -> int:
        self.ensure(x, y)
        return self.erosion[y][x] % 3

    def risk_level(self) -> int:
        tx, ty = self.target

        self.ensure(tx, ty)

        return sum(
            self.erosion[y][x] % 3
            for y in range(ty + 1)
            for x in range(tx + 1)
        )


def parse_input(data: str) -> tuple[int, Position]:
    depth_line, target_line = data.strip().splitlines()

    depth = int(depth_line.removeprefix("depth: "))
    x, y = map(int, target_line.removeprefix("target: ").split(","))

    return depth, (x, y)


def rescue(cave: Cave) -> int:
    tx, ty = cave.target

    start: State = (0, 0, TORCH)
    goal: State = (tx, ty, TORCH)

    def heuristic(state: State) -> int:
        x, y, tool = state

        distance = abs(tx - x) + abs(ty - y)
        switch_cost = 7 if tool != TORCH else 0

        return distance + switch_cost

    queue: list[tuple[int, int, State]] = [
        (heuristic(start), 0, start)
    ]

    best: dict[State, int] = {start: 0}

    while queue:
        _, minutes, state = heappop(queue)

        if minutes != best[state]:
            continue

        if state == goal:
            return minutes

        x, y, tool = state
        region = cave.region(x, y)

        # Switch equipment.
        moves: list[tuple[State, int]] = [
            ((x, y, new_tool), 7)
            for new_tool in TOOLS
            if new_tool != tool and new_tool != region
        ]

        # Move to adjacent regions.
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy

            if nx < 0 or ny < 0:
                continue

            if cave.region(nx, ny) != tool:
                moves.append(((nx, ny, tool), 1))

        for neighbour, cost in moves:
            total = minutes + cost

            if total < best.get(neighbour, float("inf")):
                best[neighbour] = total

                heappush(
                    queue,
                    (total + heuristic(neighbour), total, neighbour),
                )

    raise ValueError("No route to target")


depth, target = parse_input(Path("day22.txt").read_text())
cave = Cave(depth, target)

# Part 1
print(cave.risk_level())

# Part 2
print(rescue(cave))

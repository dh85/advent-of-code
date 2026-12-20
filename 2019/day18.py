from collections import deque
from collections.abc import Iterator
from functools import cache
from heapq import heappop, heappush
from pathlib import Path

type Position = tuple[int, int]
type Maze = dict[Position, str]
type Graph = dict[Position, list[tuple[Position, int]]]

DIRECTIONS = [
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
]


def parse_maze(data: str) -> Maze:
    return {
        (x, y): tile
        for y, row in enumerate(data.strip().splitlines())
        for x, tile in enumerate(row)
        if tile != "#"
    }


def key_bit(key: str) -> int:
    return 1 << (ord(key.lower()) - ord("a"))


def split_vault(maze: Maze) -> Maze:
    maze = maze.copy()

    x, y = next(
        position
        for position, tile in maze.items()
        if tile == "@"
    )

    for dy in range(-1, 2):
        for dx in range(-1, 2):
            position = (x + dx, y + dy)

            if dx != 0 and dy != 0:
                maze[position] = "@"
            else:
                maze.pop(position, None)

    return maze


def build_graph(maze: Maze) -> Graph:
    points = {
        position
        for position, tile in maze.items()
        if tile != "."
    }

    graph: Graph = {point: [] for point in points}

    for source in points:
        queue = deque([(source, 0)])
        visited = {source}

        while queue:
            (x, y), distance = queue.popleft()

            for dx, dy in DIRECTIONS:
                neighbour = (x + dx, y + dy)

                if neighbour not in maze or neighbour in visited:
                    continue

                visited.add(neighbour)

                if neighbour in points:
                    graph[source].append(
                        (neighbour, distance + 1)
                    )
                else:
                    queue.append(
                        (neighbour, distance + 1)
                    )

    return graph


def reachable_keys(
    maze: Maze,
    graph: Graph,
    start: Position,
    collected: int,
) -> Iterator[tuple[Position, int, int]]:
    queue = [(0, start)]
    distances = {start: 0}

    while queue:
        distance, position = heappop(queue)

        if distance != distances[position]:
            continue

        tile = maze[position]

        if tile.islower() and not collected & key_bit(tile):
            yield position, distance, key_bit(tile)
            continue

        for neighbour, length in graph[position]:
            tile = maze[neighbour]

            if tile.isupper() and not collected & key_bit(tile):
                continue

            new_distance = distance + length

            if (
                neighbour not in distances
                or new_distance < distances[neighbour]
            ):
                distances[neighbour] = new_distance
                heappush(queue, (new_distance, neighbour))


def shortest_key_collection(maze: Maze) -> int:
    graph = build_graph(maze)

    starts = tuple(
        position
        for position, tile in maze.items()
        if tile == "@"
    )

    all_keys = 0

    for tile in maze.values():
        if tile.islower():
            all_keys |= key_bit(tile)

    @cache
    def available_keys(
        position: Position,
        collected: int,
    ) -> tuple[tuple[Position, int, int], ...]:
        return tuple(
            reachable_keys(maze, graph, position, collected)
        )

    @cache
    def search(
        positions: tuple[Position, ...],
        collected: int,
    ) -> int | None:
        if collected == all_keys:
            return 0

        best: int | None = None

        for i, position in enumerate(positions):
            for target, distance, bit in available_keys(
                position, collected
            ):
                new_positions = (
                    positions[:i]
                    + (target,)
                    + positions[i + 1 :]
                )

                remaining = search(
                    new_positions,
                    collected | bit,
                )

                if remaining is None:
                    continue

                total = distance + remaining

                if best is None or total < best:
                    best = total

        return best

    result = search(starts, 0)

    if result is None:
        raise ValueError("Unable to collect all keys")

    return result


maze = parse_maze(Path("day18.txt").read_text())

print(f"Part 1: {shortest_key_collection(maze)}")
print(f"Part 2: {shortest_key_collection(split_vault(maze))}")

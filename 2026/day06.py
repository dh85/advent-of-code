from collections import defaultdict, deque
from math import isqrt
from pathlib import Path

type Point = tuple[int, int]

type Graph = dict[int, set[int]]


def parse_graph(lines: list[str]) -> Graph:
    graph: Graph = defaultdict(set)

    for line in lines:
        source_text, targets_text = line.split("-")
        source = int(source_text)

        for target in map(int, targets_text.split(",")):
            graph[source].add(target)
            graph[target].add(source)

    return graph


def distances_from(graph: Graph, start: int) -> dict[int, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbour in graph[node]:
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                queue.append(neighbour)

    return distances


def grid_coordinates(graph: Graph) -> dict[int, Point]:
    size = isqrt(len(graph))

    if size**2 != len(graph):
        raise ValueError("Expected a square grid")

    span = size - 1
    corners = [node for node, neighbours in graph.items() if len(neighbours) == 2]

    if len(corners) != 4:
        raise ValueError(f"Expected 4 corners, found {len(corners)}")

    distances_a = distances_from(graph, corners[0])

    corner_b = next(corner for corner in corners if distances_a[corner] == span)

    distances_b = distances_from(graph, corner_b)

    coordinates: dict[int, Point] = {}

    for node in graph:
        x = (distances_a[node] - distances_b[node] + span) // 2
        y = distances_a[node] - x

        coordinates[node] = (x, y)

    return coordinates


def find_centre(coordinates: dict[int, Point]) -> int:
    size = isqrt(len(coordinates))

    if size % 2 == 0:
        raise ValueError("Expected an odd-sized grid")

    middle = size // 2

    return next(
        node for node, point in coordinates.items() if point == (middle, middle)
    )


def subtract(a: Point, b: Point) -> Point:
    return a[0] - b[0], a[1] - b[1]


def cross(a: Point, b: Point) -> int:
    return a[0] * b[1] - a[1] * b[0]


def locate_light(
    coordinates: dict[int, Point],
    anchors: dict[int, Point],
    target: int,
) -> Point:
    if len(anchors) != 3:
        raise ValueError("Expected exactly three anchor points")

    p1, p2, p3 = (coordinates[node] for node in anchors)
    q1, q2, q3 = anchors.values()

    local_u = subtract(p2, p1)
    local_v = subtract(p3, p1)
    offset = subtract(coordinates[target], p1)

    determinant = cross(local_u, local_v)

    if determinant == 0:
        raise ValueError("Anchor points must not be collinear")

    a = cross(offset, local_v)
    b = cross(local_u, offset)

    world_u = subtract(q2, q1)
    world_v = subtract(q3, q1)

    x, remainder_x = divmod(
        a * world_u[0] + b * world_v[0],
        determinant,
    )

    y, remainder_y = divmod(
        a * world_u[1] + b * world_v[1],
        determinant,
    )

    if remainder_x or remainder_y:
        raise ValueError("Expected integer coordinates")

    return q1[0] + x, q1[1] + y


def part1(data: str) -> int:
    graph = parse_graph(data.splitlines())

    coordinates = grid_coordinates(graph)

    return find_centre(coordinates)


def part2(data: str) -> str:
    graph = parse_graph(data.splitlines())

    coordinates = grid_coordinates(graph)

    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    x, y = locate_light(coordinates, anchors, 2026)

    return f"{x},{y}"


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

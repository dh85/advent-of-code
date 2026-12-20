import re
from collections import deque
from heapq import heapify, heappop, heappush
from pathlib import Path

type Point = tuple[int, int]
type Graph = dict[Point, dict[Point, int]]


def parse_rooms(
    text: str,
) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    parts = re.split(
        r'^Room "([^"]+)":\s*',
        text,
        flags=re.MULTILINE,
    )

    recursive: dict[str, list[str]] = {}
    mundane: dict[str, list[str]] = {}

    for name, body in zip(
        parts[1::2], parts[2::2], strict=True
    ):
        template, layout = re.split(r"\n\s*\n", body.strip())

        recursive[name] = template.splitlines()
        mundane[name] = layout.splitlines()

    return recursive, mundane

def add_edge(
    graph: Graph,
    a: Point,
    b: Point,
    weight: int,
) -> None:
    if a == b:
        return

    first = graph.setdefault(a, {})
    second = graph.setdefault(b, {})

    if b not in first or weight < first[b]:
        first[b] = weight
        second[a] = weight


def compress(graph: Graph, size: int) -> Graph:
    def boundary(point: Point) -> bool:
        y, x = point
        return y in (0, size - 1) or x in (0, size - 1)

    def removable(point: Point) -> bool:
        if not boundary(point):
            return len(graph[point]) <= 2

        y, x = point
        corner = (
            y in (0, size - 1)
            and x in (0, size - 1)
        )

        return not graph[point] and not corner

    queue = deque(
        point for point in graph if removable(point)
    )

    while queue:
        point = queue.popleft()

        if point not in graph or not removable(point):
            continue

        connections = graph.pop(point)

        for neighbour in connections:
            del graph[neighbour][point]

        # Contract a two-edge path into one weighted edge.
        if len(connections) == 2:
            (a, w1), (b, w2) = connections.items()
            add_edge(graph, a, b, w1 + w2)

        for neighbour in connections:
            if removable(neighbour):
                queue.append(neighbour)

    # Discard components that cannot reach the boundary.
    reachable = {
        point for point in graph if boundary(point)
    }

    queue = deque(reachable)

    while queue:
        point = queue.popleft()

        for neighbour in graph[point]:
            if neighbour not in reachable:
                reachable.add(neighbour)
                queue.append(neighbour)

    return {
        point: graph[point]
        for point in reachable
    }

def mundane_graph(layout: list[str]) -> Graph:
    graph: Graph = {
        (y, x): {}
        for y, row in enumerate(layout)
        for x, tile in enumerate(row)
        if tile == "."
    }

    for y, x in graph:
        for neighbour in ((y + 1, x), (y, x + 1)):
            if neighbour in graph:
                add_edge(graph, (y, x), neighbour, 1)

    return compress(graph, len(layout))

def expand(
    template: list[str],
    children: dict[str, Graph],
    child_size: int,
) -> Graph:
    graph: Graph = {}

    for row, line in enumerate(template):
        for col, name in enumerate(line):
            child = children[name]

            dy = row * child_size
            dx = col * child_size

            # Copy the child's compressed graph.
            for (y, x), connections in child.items():
                point = (y + dy, x + dx)
                graph.setdefault(point, {})

                for (ny, nx), weight in connections.items():
                    if (y, x) < (ny, nx):
                        add_edge(
                            graph,
                            point,
                            (ny + dy, nx + dx),
                            weight,
                        )

            # Connect adjacent rooms through their doorways.
            for y, x in child:
                point = (y + dy, x + dx)

                if y == 0 and row > 0:
                    above = (point[0] - 1, point[1])

                    if above in graph:
                        add_edge(graph, point, above, 1)

                if x == 0 and col > 0:
                    left = (point[0], point[1] - 1)

                    if left in graph:
                        add_edge(graph, point, left, 1)

    return compress(graph, len(template) * child_size)

def shortest_path(graph: Graph, size: int) -> int:
    distances = {
        point: 0
        for point in graph
        if point[1] == 0
    }

    heap = [
        (distance, point)
        for point, distance in distances.items()
    ]

    heapify(heap)

    while heap:
        distance, point = heappop(heap)

        if distance != distances[point]:
            continue

        if point[1] == size - 1:
            return distance

        for neighbour, weight in graph[point].items():
            candidate = distance + weight

            if (
                neighbour not in distances
                or candidate < distances[neighbour]
            ):
                distances[neighbour] = candidate
                heappush(heap, (candidate, neighbour))

    raise ValueError("No route through the workshop")

def solve(
    recursive: dict[str, list[str]],
    mundane: dict[str, list[str]],
    expansions: int,
) -> int:
    graphs = {
        name: mundane_graph(layout)
        for name, layout in mundane.items()
    }

    size = len(mundane["T"])
    multiplier = len(recursive["T"])

    # Include the initial recursive deployment of T.
    for _ in range(expansions + 1):
        graphs = {
            name: expand(template, graphs, size)
            for name, template in recursive.items()
        }

        size *= multiplier

    return shortest_path(graphs["T"], size)


recursive, mundane = parse_rooms(
    Path("day12.txt").read_text()
)

# Part 1
print(solve(recursive, mundane, expansions=8))

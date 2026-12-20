from collections import defaultdict, deque
from pathlib import Path

type Position = tuple[int, int]

type Graph = dict[Position, set[Position]]

DIRECTIONS = {
    "N": (0, -1),
    "S": (0, 1),
    "E": (1, 0),
    "W": (-1, 0),
}


def build_map(route: str) -> Graph:
    graph: Graph = defaultdict(set)
    graph[0, 0] = set()

    current: set[Position] = {(0, 0)}
    stack: list[tuple[set[Position], set[Position]]] = []

    for char in route.strip().removeprefix("^").removesuffix("$"):
        if char in DIRECTIONS:
            dx, dy = DIRECTIONS[char]
            following: set[Position] = set()

            for x, y in current:
                destination = (x + dx, y + dy)

                graph[x, y].add(destination)
                graph[destination].add((x, y))

                following.add(destination)

            current = following

        elif char == "(":
            stack.append((current.copy(), set()))

        elif char == "|":
            start, ends = stack[-1]

            ends.update(current)
            current = start.copy()

        elif char == ")":
            _, ends = stack.pop()

            ends.update(current)
            current = ends

        else:
            raise ValueError(f"Unexpected character: {char}")

    return graph


def shortest_distances(graph: Graph) -> dict[Position, int]:
    distances: dict[Position, int] = {(0, 0): 0}
    queue: deque[Position] = deque([(0, 0)])

    while queue:
        room = queue.popleft()

        for neighbour in graph[room]:
            if neighbour not in distances:
                distances[neighbour] = distances[room] + 1
                queue.append(neighbour)

    return distances


def solve(data: str) -> tuple[int, int]:
    route = data

    graph = build_map(route)

    distances = shortest_distances(graph)

    answer1 = max(distances.values())

    return answer1, sum(distance >= 1000 for distance in distances.values())


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

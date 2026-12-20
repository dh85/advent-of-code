from pathlib import Path


def solve(data: str) -> tuple[int, int]:
    graph: dict[int, set[int]] = {}

    for line in data.splitlines():
        program, neighbours = line.split(" <-> ")
        graph[int(program)] = set(map(int, neighbours.split(", ")))

    def connected_group(start: int) -> set[int]:
        visited = {start}
        stack = [start]

        while stack:
            current = stack.pop()

            for neighbour in graph[current] - visited:
                visited.add(neighbour)
                stack.append(neighbour)

        return visited

    group_zero = connected_group(0)

    answer1 = len(group_zero)

    remaining = set(graph) - group_zero

    groups = 1

    while remaining:
        group = connected_group(next(iter(remaining)))
        remaining.difference_update(group)
        groups += 1

    return answer1, groups


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

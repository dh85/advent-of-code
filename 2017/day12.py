from pathlib import Path

graph: dict[int, set[int]] = {}

for line in Path("day12.txt").read_text().splitlines():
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


# Part 1
group_zero = connected_group(0)
print(len(group_zero))

# Part 2
remaining = set(graph) - group_zero
groups = 1

while remaining:
    group = connected_group(next(iter(remaining)))
    remaining.difference_update(group)
    groups += 1

print(groups)

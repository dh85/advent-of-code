from pathlib import Path

TARGET = 150


def count_combinations(
    containers: list[int],
    target: int,
) -> tuple[int, int]:
    ways = [0] * (target + 1)
    minimum = [len(containers) + 1] * (target + 1)
    minimum_ways = [0] * (target + 1)

    ways[0] = 1
    minimum[0] = 0
    minimum_ways[0] = 1

    for capacity in containers:
        for volume in range(target, capacity - 1, -1):
            previous = volume - capacity

            if ways[previous] == 0:
                continue

            # Part 1: Count all combinations.
            ways[volume] += ways[previous]

            # Part 2: Track optimal combinations.
            candidate = minimum[previous] + 1

            if candidate < minimum[volume]:
                minimum[volume] = candidate
                minimum_ways[volume] = minimum_ways[previous]

            elif candidate == minimum[volume]:
                minimum_ways[volume] += minimum_ways[previous]

    return ways[target], minimum_ways[target]


containers = list(map(
    int,
    Path("day17.txt").read_text().splitlines(),
))

part1, part2 = count_combinations(containers, TARGET)

print(part1)
print(part2)

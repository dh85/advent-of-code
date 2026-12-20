import re
from dataclasses import dataclass
from heapq import heappop, heappush
from pathlib import Path

type Position = tuple[int, int, int]

type Cube = tuple[int, int, int, int]

type SearchEntry = tuple[int, int, int, int, int, int]


@dataclass(frozen=True)
class Nanobot:
    position: Position
    radius: int


def parse_input(data: str) -> list[Nanobot]:
    bots: list[Nanobot] = []

    for line in data.strip().splitlines():
        x, y, z, radius = map(int, re.findall(r"-?\d+", line))
        bots.append(Nanobot((x, y, z), radius))

    return bots


def manhattan(a: Position, b: Position) -> int:
    return sum(abs(x - y) for x, y in zip(a, b, strict=True))


def strongest_range(bots: list[Nanobot]) -> int:
    strongest = max(bots, key=lambda bot: bot.radius)

    return sum(
        manhattan(strongest.position, bot.position) <= strongest.radius for bot in bots
    )


def distance_to_cube(point: Position, cube: Cube) -> int:
    x, y, z, size = cube

    return sum(
        max(low - coordinate, 0, coordinate - (low + size - 1))
        for coordinate, low in zip(point, (x, y, z), strict=True)
    )


def best_distance(bots: list[Nanobot]) -> int:
    min_x = min(bot.position[0] - bot.radius for bot in bots)
    min_y = min(bot.position[1] - bot.radius for bot in bots)
    min_z = min(bot.position[2] - bot.radius for bot in bots)

    max_x = max(bot.position[0] + bot.radius for bot in bots)
    max_y = max(bot.position[1] + bot.radius for bot in bots)
    max_z = max(bot.position[2] + bot.radius for bot in bots)

    span = max(
        max_x - min_x + 1,
        max_y - min_y + 1,
        max_z - min_z + 1,
    )

    # Round up to the next power of two.
    size = 1 << (span - 1).bit_length()

    queue: list[SearchEntry] = []

    def push(cube: Cube) -> None:
        count = sum(distance_to_cube(bot.position, cube) <= bot.radius for bot in bots)

        if count == 0:
            return

        x, y, z, size = cube
        distance = distance_to_cube((0, 0, 0), cube)

        heappush(queue, (-count, distance, size, x, y, z))

    push((min_x, min_y, min_z, size))

    while queue:
        _, distance, size, x, y, z = heappop(queue)

        if size == 1:
            return distance

        half = size // 2

        # Subdivide into eight smaller cubes.
        for dx in (0, half):
            for dy in (0, half):
                for dz in (0, half):
                    push((x + dx, y + dy, z + dz, half))

    raise ValueError("No suitable position found")


def part1(data: str) -> int:
    bots = parse_input(data)

    return strongest_range(bots)


def part2(data: str) -> int:
    bots = parse_input(data)

    return best_distance(bots)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

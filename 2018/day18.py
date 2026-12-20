from pathlib import Path

type Grid = tuple[str, ...]


def next_minute(grid: Grid) -> Grid:
    height = len(grid)
    width = len(grid[0])

    result: list[str] = []

    for y, row in enumerate(grid):
        next_row: list[str] = []

        for x, acre in enumerate(row):
            adjacent = [
                grid[ny][nx]
                for ny in range(max(0, y - 1), min(height, y + 2))
                for nx in range(max(0, x - 1), min(width, x + 2))
                if (nx, ny) != (x, y)
            ]

            trees = adjacent.count("|")
            lumberyards = adjacent.count("#")

            match acre:
                case ".":
                    next_row.append("|" if trees >= 3 else ".")

                case "|":
                    next_row.append("#" if lumberyards >= 3 else "|")

                case "#":
                    next_row.append("#" if trees and lumberyards else ".")

        result.append("".join(next_row))

    return tuple(result)


def resource_value(grid: Grid) -> int:
    trees = sum(row.count("|") for row in grid)
    lumberyards = sum(row.count("#") for row in grid)

    return trees * lumberyards


def simulate(grid: Grid, minutes: int) -> int:
    seen: dict[Grid, int] = {}
    minute = 0

    while minute < minutes:
        if grid in seen:
            cycle_length = minute - seen[grid]
            remaining = (minutes - minute) % cycle_length

            for _ in range(remaining):
                grid = next_minute(grid)

            return resource_value(grid)

        seen[grid] = minute

        grid = next_minute(grid)
        minute += 1

    return resource_value(grid)


def part1(data: str) -> int:
    grid = tuple(data.strip().splitlines())

    return simulate(grid, 10)


def part2(data: str) -> int:
    grid = tuple(data.strip().splitlines())

    return simulate(grid, 1000000000)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

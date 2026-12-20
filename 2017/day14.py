from functools import reduce
from operator import xor
from pathlib import Path


def knot_hash(text: str) -> str:
    lengths = [*list(text.encode("ascii")), 17, 31, 73, 47, 23]

    numbers = list(range(256))
    position = 0
    skip = 0

    for _ in range(64):
        for length in lengths:
            for i in range(length // 2):
                left = (position + i) % 256
                right = (position + length - 1 - i) % 256

                numbers[left], numbers[right] = numbers[right], numbers[left]

            position = (position + length + skip) % 256
            skip += 1

    dense = [reduce(xor, numbers[i : i + 16]) for i in range(0, 256, 16)]

    return bytes(dense).hex()


def build_grid(key: str) -> list[int]:
    return [int(knot_hash(f"{key}-{row}"), 16) for row in range(128)]


def count_regions(grid: list[int]) -> int:
    remaining = {
        (x, y)
        for y, row in enumerate(grid)
        for x in range(128)
        if row & (1 << (127 - x))
    }

    regions = 0

    while remaining:
        stack = [remaining.pop()]
        regions += 1

        while stack:
            x, y = stack.pop()

            for neighbour in (
                (x - 1, y),
                (x + 1, y),
                (x, y - 1),
                (x, y + 1),
            ):
                if neighbour in remaining:
                    remaining.remove(neighbour)
                    stack.append(neighbour)

    return regions


def solve(data: str) -> tuple[int, int]:
    key = data.strip()

    grid = build_grid(key)

    answer1 = sum(row.bit_count() for row in grid)

    return answer1, count_regions(grid)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

from functools import reduce
from operator import xor
from pathlib import Path


def sparse_hash(
    lengths: list[int],
    size: int = 256,
    rounds: int = 1,
) -> list[int]:
    numbers = list(range(size))
    position = 0
    skip = 0

    for _ in range(rounds):
        for length in lengths:
            for i in range(length // 2):
                left = (position + i) % size
                right = (position + length - 1 - i) % size

                numbers[left], numbers[right] = numbers[right], numbers[left]

            position = (position + length + skip) % size
            skip += 1

    return numbers


def knot_hash(text: str) -> str:
    lengths = [*list(text.encode("ascii")), 17, 31, 73, 47, 23]

    sparse = sparse_hash(lengths, rounds=64)

    dense = [reduce(xor, sparse[i : i + 16]) for i in range(0, len(sparse), 16)]

    return bytes(dense).hex()


def part1(data: str) -> int:
    data = data.strip()

    lengths = list(map(int, data.split(",")))

    numbers = sparse_hash(lengths)

    return numbers[0] * numbers[1]


def part2(data: str) -> str:
    data = data.strip()

    return knot_hash(data)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

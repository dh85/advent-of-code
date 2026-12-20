from pathlib import Path


def redistribute(banks: list[int]) -> tuple[int, int]:
    banks = banks.copy()
    size = len(banks)
    seen: dict[tuple[int, ...], int] = {}
    cycles = 0

    while tuple(banks) not in seen:
        seen[tuple(banks)] = cycles

        index = banks.index(max(banks))
        blocks = banks[index]
        banks[index] = 0

        quotient, remainder = divmod(blocks, size)

        for i in range(size):
            banks[i] += quotient

        for i in range(1, remainder + 1):
            banks[(index + i) % size] += 1

        cycles += 1

    return cycles, cycles - seen[tuple(banks)]


def solve(data: str) -> tuple[int, int]:
    banks = list(map(int, data.split()))

    part1, part2 = redistribute(banks)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

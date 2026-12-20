from pathlib import Path


def josephus(n: int) -> int:
    power = 1 << (n.bit_length() - 1)
    return 2 * (n - power) + 1


def josephus_across(n: int) -> int:
    power = 1

    while power * 3 <= n:
        power *= 3

    if n == power:
        return n

    if n <= 2 * power:
        return n - power

    return 2 * n - 3 * power


def part1(data: str) -> int:
    elves = int(data.strip())

    return josephus(elves)


def part2(data: str) -> int:
    elves = int(data.strip())

    return josephus_across(elves)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

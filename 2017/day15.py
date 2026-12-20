from pathlib import Path

FACTOR_A = 16807

FACTOR_B = 48271

MODULUS = 2147483647

MASK = 0xFFFF


def judge(a: int, b: int, pairs: int = 40_000_000) -> int:
    matches = 0

    for _ in range(pairs):
        a = (a * FACTOR_A) % MODULUS
        b = (b * FACTOR_B) % MODULUS

        if (a & MASK) == (b & MASK):
            matches += 1

    return matches


def judge_filtered(a: int, b: int, pairs: int = 5_000_000) -> int:
    matches = 0

    for _ in range(pairs):
        a = (a * FACTOR_A) % MODULUS
        while a & 3:
            a = (a * FACTOR_A) % MODULUS

        b = (b * FACTOR_B) % MODULUS
        while b & 7:
            b = (b * FACTOR_B) % MODULUS

        if (a & MASK) == (b & MASK):
            matches += 1

    return matches


def part1(data: str) -> int:
    a, b = [int(line.split()[-1]) for line in data.splitlines()]

    return judge(a, b)


def part2(data: str) -> int:
    a, b = [int(line.split()[-1]) for line in data.splitlines()]

    return judge_filtered(a, b)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

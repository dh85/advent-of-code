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


elves = int(Path("day19.txt").read_text().strip())

# Part 1
print(josephus(elves))

# Part 2
print(josephus_across(elves))

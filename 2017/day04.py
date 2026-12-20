from pathlib import Path


def is_valid(words: list[str]) -> bool:
    return len(words) == len(set(words))


def is_valid_part2(words: list[str]) -> bool:
    return len(words) == len({"".join(sorted(word)) for word in words})


passphrases = [
    line.split()
    for line in Path("day04.txt").read_text().splitlines()
]

# Part 1
print(sum(map(is_valid, passphrases)))

# Part 2
print(sum(map(is_valid_part2, passphrases)))

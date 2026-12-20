from pathlib import Path


def part1(data: str) -> int:
    valid = 0

    for line in data.splitlines():
        policy, letter, password = line.split()
        minimum, maximum = map(int, policy.split("-"))
        count = password.count(letter.removesuffix(":"))
        valid += minimum <= count <= maximum

    return valid


def part2(data: str) -> int:
    valid = 0

    for line in data.splitlines():
        policy, letter, password = line.split()
        first, second = map(int, policy.split("-"))
        letter = letter.removesuffix(":")
        valid += (password[first - 1] == letter) ^ (password[second - 1] == letter)

    return valid


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

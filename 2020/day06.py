from pathlib import Path


def part1(data: str) -> int:
    return sum(len(set("".join(group.split()))) for group in data.strip().split("\n\n"))


def part2(data: str) -> int:
    total = 0

    for group in data.strip().split("\n\n"):
        answers = [set(person) for person in group.split()]
        if answers:
            total += len(set.intersection(*answers))

    return total


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

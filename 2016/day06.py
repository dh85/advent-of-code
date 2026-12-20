from collections import Counter
from pathlib import Path


def solve(data: str) -> tuple[str, str]:
    messages = data.splitlines()

    part1: list[str] = []

    part2: list[str] = []

    for column in zip(*messages, strict=True):
        counts = Counter(column)

        part1.append(max(counts, key=counts.__getitem__))
        part2.append(min(counts, key=counts.__getitem__))

    answer1 = "".join(part1)

    return answer1, "".join(part2)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

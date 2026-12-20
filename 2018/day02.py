from collections import Counter
from pathlib import Path


def checksum(box_ids: list[str]) -> int:
    twos = threes = 0

    for box_id in box_ids:
        counts = Counter(box_id).values()

        twos += 2 in counts
        threes += 3 in counts

    return twos * threes


def common_letters(box_ids: list[str]) -> str:
    for i in range(len(box_ids[0])):
        seen: dict[str, str] = {}

        for box_id in box_ids:
            signature = box_id[:i] + box_id[i + 1 :]

            if signature in seen and seen[signature] != box_id[i]:
                return signature

            seen[signature] = box_id[i]

    raise ValueError("No matching box IDs found")


def part1(data: str) -> int:
    box_ids = data.splitlines()

    return checksum(box_ids)


def part2(data: str) -> str:
    box_ids = data.splitlines()

    return common_letters(box_ids)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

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
            signature = box_id[:i] + box_id[i + 1:]

            if signature in seen and seen[signature] != box_id[i]:
                return signature

            seen[signature] = box_id[i]

    raise ValueError("No matching box IDs found")


box_ids = Path("day02.txt").read_text().splitlines()

# Part 1
print(checksum(box_ids))

# Part 2
print(common_letters(box_ids))

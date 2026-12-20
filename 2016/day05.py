from collections.abc import Iterator
from hashlib import md5
from itertools import count
from pathlib import Path


def interesting_hashes(door_id: str) -> Iterator[bytes]:
    base = md5(door_id.encode(), usedforsecurity=False)

    for index in count():
        hasher = base.copy()
        hasher.update(str(index).encode())

        digest = hasher.digest()

        if digest[0] == digest[1] == 0 and digest[2] < 16:
            yield digest


def passwords(door_id: str) -> tuple[str, str]:
    part1: list[str] = []
    part2 = ["_"] * 8

    for digest in interesting_hashes(door_id):
        position = digest[2]

        # Part 1: Fill sequentially.
        if len(part1) < 8:
            part1.append(format(position, "x"))

        # Part 2: Fill the specified position only once.
        if position < 8 and part2[position] == "_":
            part2[position] = format(digest[3] >> 4, "x")

        if len(part1) == 8 and "_" not in part2:
            break

    return "".join(part1), "".join(part2)


door_id = Path("day05.txt").read_text().strip()

part1, part2 = passwords(door_id)

print(part1)
print(part2)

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


def solve(data: str) -> tuple[str, str]:
    door_id = data.strip()

    part1, part2 = passwords(door_id)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

from collections import deque
from hashlib import md5
from pathlib import Path

type State = tuple[int, int, str]

DIRECTIONS = (
    ("U", 0, -1),
    ("D", 0, 1),
    ("L", -1, 0),
    ("R", 1, 0),
)

OPEN = frozenset("bcdef")


def explore(passcode: str) -> tuple[str, int]:
    base = md5(passcode.encode(), usedforsecurity=False)

    queue: deque[State] = deque([(0, 0, "")])

    shortest: str | None = None
    longest = 0

    while queue:
        x, y, path = queue.popleft()

        if (x, y) == (3, 3):
            if shortest is None:
                shortest = path

            longest = max(longest, len(path))
            continue

        hasher = base.copy()
        hasher.update(path.encode())

        doors = hasher.hexdigest()[:4]

        for (direction, dx, dy), door in zip(
            DIRECTIONS, doors, strict=True
        ):
            nx, ny = x + dx, y + dy

            if door in OPEN and 0 <= nx < 4 and 0 <= ny < 4:
                queue.append((nx, ny, path + direction))

    if shortest is None:
        raise ValueError("No path to the vault")

    return shortest, longest


passcode = Path("day17.txt").read_text().strip()

part1, part2 = explore(passcode)

print(part1)
print(part2)

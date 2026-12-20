import re
from pathlib import Path
from sys import getrecursionlimit, setrecursionlimit

Position = tuple[int, int]


def parse_clay(data: str) -> set[Position]:
    clay: set[Position] = set()

    for line in data.splitlines():
        fixed, low, high = map(int, re.findall(r"\d+", line))

        if line.startswith("x="):
            clay.update((fixed, y) for y in range(low, high + 1))
        else:
            clay.update((x, fixed) for x in range(low, high + 1))

    return clay


def simulate(clay: set[Position]) -> tuple[int, int]:
    min_y = min(y for _, y in clay)
    max_y = max(y for _, y in clay)

    setrecursionlimit(max(getrecursionlimit(), max_y + 100))

    reached: set[Position] = set()
    settled: set[Position] = set()

    def fill(x: int, y: int) -> bool:
        """Return True if water is supported at this position."""
        position = (x, y)

        # Water escapes beyond the bottom of the scan.
        if y > max_y:
            return False

        # Clay and settled water provide support.
        if position in clay or position in settled:
            return True

        # An already explored, unsettled path drains away.
        if position in reached:
            return False

        reached.add(position)

        # Water must flow down before spreading sideways.
        if not fill(x, y + 1):
            return False

        left = right = x
        left_wall = right_wall = False

        # Spread left.
        while (left - 1, y) not in clay:
            left -= 1
            reached.add((left, y))

            if not fill(left, y + 1):
                break
        else:
            left_wall = True

        # Spread right.
        while (right + 1, y) not in clay:
            right += 1
            reached.add((right, y))

            if not fill(right, y + 1):
                break
        else:
            right_wall = True

        # Water settles only if contained on both sides.
        if left_wall and right_wall:
            settled.update((px, y) for px in range(left, right + 1))
            return True

        return False

    fill(500, 0)

    reached_count = sum(min_y <= y <= max_y for _, y in reached)

    settled_count = sum(min_y <= y <= max_y for _, y in settled)

    return reached_count, settled_count


def solve(data: str) -> tuple[int, int]:
    clay = parse_clay(data)

    part1, part2 = simulate(clay)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

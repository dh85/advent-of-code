from pathlib import Path

MAX_IP = (1 << 32) - 1

type Interval = tuple[int, int]


def merge_intervals(
    intervals: list[Interval],
) -> list[Interval]:
    merged: list[Interval] = []

    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1] + 1:
            previous_start, previous_end = merged[-1]

            merged[-1] = (
                previous_start,
                max(previous_end, end),
            )
        else:
            merged.append((start, end))

    return merged


def lowest_allowed(intervals: list[Interval]) -> int:
    candidate = 0

    for start, end in intervals:
        if candidate < start:
            return candidate

        candidate = max(candidate, end + 1)

    if candidate > MAX_IP:
        raise ValueError("All IP addresses are blocked")

    return candidate


intervals: list[Interval] = []

for line in Path("day20.txt").read_text().splitlines():
    start, end = map(int, line.split("-"))
    intervals.append((start, end))

blocked = merge_intervals(intervals)

# Part 1
print(lowest_allowed(blocked))

# Part 2
blocked_count = sum(
    end - start + 1
    for start, end in blocked
)

print((1 << 32) - blocked_count)

from pathlib import Path

SEAT_BITS = str.maketrans("FBLR", "0101")


def seat_id(boarding_pass: str) -> int:
    return int(boarding_pass.translate(SEAT_BITS), 2)


def part1(data: str) -> int:
    return max(map(seat_id, data.splitlines()))


def part2(data: str) -> int:
    seats = set(map(seat_id, data.splitlines()))

    for seat in range(min(seats) + 1, max(seats)):
        if seat not in seats and seat - 1 in seats and seat + 1 in seats:
            return seat

    raise ValueError("No missing seat with occupied neighbours")


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

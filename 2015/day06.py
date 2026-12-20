from functools import reduce
from operator import or_
from pathlib import Path

SIZE = 1000


def increase(planes: list[int], mask: int, bit: int = 0) -> None:
    carry = mask

    while carry:
        previous = planes[bit]
        planes[bit] = previous ^ carry
        carry &= previous
        bit += 1


def decrease(planes: list[int], mask: int) -> None:
    # Exclude lights whose brightness is already zero.
    borrow = mask & reduce(or_, planes, 0)

    bit = 0

    while borrow:
        previous = planes[bit]
        planes[bit] = previous ^ borrow
        borrow &= ~previous
        bit += 1


def solve(data: str) -> tuple[int, int]:
    instructions = data.splitlines()

    lights = [0] * SIZE

    # Brightness cannot exceed twice the instruction count.
    bits = (2 * len(instructions)).bit_length()

    brightness = [[0] * bits for _ in range(SIZE)]

    for line in instructions:
        action, start, _, end = line.rsplit(" ", 3)

        x1, y1 = map(int, start.split(","))
        x2, y2 = map(int, end.split(","))

        mask = ((1 << (x2 - x1 + 1)) - 1) << x1

        for y in range(y1, y2 + 1):
            match action:
                case "turn on":
                    lights[y] |= mask
                    increase(brightness[y], mask)

                case "turn off":
                    lights[y] &= ~mask
                    decrease(brightness[y], mask)

                case "toggle":
                    lights[y] ^= mask
                    increase(brightness[y], mask, bit=1)

                case _:
                    raise ValueError(f"Invalid action: {action}")

    answer1 = sum(row.bit_count() for row in lights)

    return answer1, sum(
        (
            plane.bit_count() << bit
            for row in brightness
            for bit, plane in enumerate(row)
        )
    )


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

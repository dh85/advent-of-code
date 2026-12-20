from pathlib import Path


def minimum_instructions(barcode: str) -> int:
    colours = set(barcode) - {"?"}

    if len(colours) <= 1:
        return 1

    masks = {
        colour: int(
            "".join("1" if c == colour else "0" for c in reversed(barcode)),
            2,
        )
        for colour in colours
    }

    known = sum(masks.values())

    others = {colour: known ^ mask for colour, mask in masks.items()}

    # Each set bit represents an incompatible distance.
    conflicts = 0

    for i, colour in enumerate(barcode):
        if colour != "?":
            conflicts |= others[colour] >> i

    # Convert the bitmask into an indexable string of distances.
    bad = format(conflicts, f"0{len(barcode)}b")[::-1]

    # A period is valid if none of its multiples are conflicting.
    return next(
        period
        for period in range(len(colours), len(barcode) + 1)
        if "1" not in bad[period::period]
    )


def part1(data: str) -> int:
    barcodes = data.splitlines()

    return sum(map(minimum_instructions, barcodes))


def part2(data: str) -> int:
    barcodes = data.splitlines()

    return minimum_instructions("".join(barcodes))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

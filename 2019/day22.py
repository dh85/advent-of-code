from pathlib import Path

type Shuffle = tuple[int, int]

DECK_SIZE = 10_007


def shuffle_transform(
    instructions: list[str],
    size: int,
) -> Shuffle:
    a, b = 1, 0

    for instruction in instructions:
        match instruction.split():
            case ["deal", "into", "new", "stack"]:
                a, b = -a, -b - 1

            case ["cut", amount]:
                b -= int(amount)

            case ["deal", "with", "increment", amount]:
                increment = int(amount)
                a *= increment
                b *= increment

            case _:
                raise ValueError(f"Unknown instruction: {instruction}")

        a %= size
        b %= size

    return a, b


def card_position(
    card: int,
    transform: Shuffle,
    size: int,
) -> int:
    a, b = transform
    return (a * card + b) % size


def compose(
    outer: Shuffle,
    inner: Shuffle,
    size: int,
) -> Shuffle:
    a, b = outer
    c, d = inner

    return (
        (a * c) % size,
        (a * d + b) % size,
    )


def repeat_shuffle(
    transform: Shuffle,
    repetitions: int,
    size: int,
) -> Shuffle:
    result = (1, 0)

    while repetitions > 0:
        if repetitions & 1:
            result = compose(transform, result, size)

        transform = compose(transform, transform, size)
        repetitions >>= 1

    return result


def card_at_position(
    position: int,
    transform: Shuffle,
    size: int,
) -> int:
    a, b = transform
    inverse = pow(a, -1, size)

    return ((position - b) * inverse) % size


def part1(data: str) -> int:
    instructions = data.splitlines()

    size = 10_007

    transform = shuffle_transform(instructions, size)

    return card_position(2019, transform, size)


def part2(data: str) -> int:
    instructions = data.splitlines()

    size = 119_315_717_514_047

    repetitions = 101_741_582_076_661

    transform = shuffle_transform(instructions, size)

    repeated = repeat_shuffle(transform, repetitions, size)

    return card_at_position(2020, repeated, size)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

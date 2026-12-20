from pathlib import Path


def rotate(chars: list[str], steps: int) -> list[str]:
    steps %= len(chars)
    return chars[-steps:] + chars[:-steps]


def position_rotation(index: int) -> int:
    return 1 + index + (index >= 4)


def inverse_rotation(chars: list[str], letter: str) -> list[str]:
    size = len(chars)
    current = chars.index(letter)

    candidates = [
        i for i in range(size) if (i + position_rotation(i)) % size == current
    ]

    if len(candidates) != 1:
        raise ValueError("Rotation does not have a unique inverse")

    return rotate(chars, -position_rotation(candidates[0]))


def scramble(
    password: str,
    instructions: list[str],
    reverse: bool = False,
) -> str:
    chars = list(password)
    operations = reversed(instructions) if reverse else iter(instructions)

    for instruction in operations:
        match instruction.split():
            case ["swap", "position", x, "with", "position", y]:
                i, j = int(x), int(y)
                chars[i], chars[j] = chars[j], chars[i]

            case ["swap", "letter", x, "with", "letter", y]:
                chars = [y if c == x else x if c == y else c for c in chars]

            case ["rotate", "left", steps, _]:
                chars = rotate(chars, int(steps) if reverse else -int(steps))

            case ["rotate", "right", steps, _]:
                chars = rotate(chars, -int(steps) if reverse else int(steps))

            case ["rotate", "based", "on", "position", "of", "letter", x]:
                if reverse:
                    chars = inverse_rotation(chars, x)
                else:
                    chars = rotate(chars, position_rotation(chars.index(x)))

            case ["reverse", "positions", x, "through", y]:
                i, j = int(x), int(y)
                chars[i : j + 1] = reversed(chars[i : j + 1])

            case ["move", "position", x, "to", "position", y]:
                i, j = int(x), int(y)

                if reverse:
                    i, j = j, i

                chars.insert(j, chars.pop(i))

            case _:
                raise ValueError(f"Invalid instruction: {instruction}")

    return "".join(chars)


def part1(data: str) -> str:
    instructions = data.splitlines()

    return scramble("abcdefgh", instructions)


def part2(data: str) -> str:
    instructions = data.splitlines()

    return scramble("fbgdceah", instructions, reverse=True)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

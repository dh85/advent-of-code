from pathlib import Path


def first_house(
    target: int,
    multiplier: int = 10,
    max_visits: int | None = None,
) -> int:
    goal = (target + multiplier - 1) // multiplier
    limit = goal

    presents = [0] * (limit + 1)

    for elf in range(1, limit + 1):
        end = min(limit, elf * max_visits) if max_visits is not None else limit

        for house in range(elf, end + 1, elf):
            presents[house] += elf

    return next(house for house in range(1, limit + 1) if presents[house] >= goal)


def part1(data: str) -> int:
    target = int(data.strip())

    return first_house(target)


def part2(data: str) -> int:
    target = int(data.strip())

    return first_house(target, multiplier=11, max_visits=50)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

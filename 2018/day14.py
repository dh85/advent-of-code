from pathlib import Path


def scores_after(target: int) -> str:
    recipes = bytearray([3, 7])
    elf1, elf2 = 0, 1

    while len(recipes) < target + 10:
        score1 = recipes[elf1]
        score2 = recipes[elf2]

        total = score1 + score2

        if total >= 10:
            recipes.append(1)

        recipes.append(total % 10)

        elf1 = (elf1 + score1 + 1) % len(recipes)
        elf2 = (elf2 + score2 + 1) % len(recipes)

    return "".join(str(score) for score in recipes[target : target + 10])


def recipes_before(sequence: str) -> int:
    target = bytes(int(digit) for digit in sequence)

    recipes = bytearray([3, 7])
    elf1, elf2 = 0, 1

    initial = recipes.find(target)

    if initial != -1:
        return initial

    while True:
        score1 = recipes[elf1]
        score2 = recipes[elf2]

        total = score1 + score2

        if total >= 10:
            recipes.append(1)

            if recipes.endswith(target):
                return len(recipes) - len(target)

        recipes.append(total % 10)

        if recipes.endswith(target):
            return len(recipes) - len(target)

        elf1 = (elf1 + score1 + 1) % len(recipes)
        elf2 = (elf2 + score2 + 1) % len(recipes)


def part1(data: str) -> str:
    data = data.strip()

    return scores_after(int(data))


def part2(data: str) -> int:
    data = data.strip()

    return recipes_before(data)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

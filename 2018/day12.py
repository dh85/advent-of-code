from pathlib import Path


def parse_input(data: str) -> tuple[set[int], set[str]]:
    initial, rules = data.strip().split("\n\n")

    plants = {
        i for i, pot in enumerate(initial.removeprefix("initial state: ")) if pot == "#"
    }

    growing_rules: set[str] = set()

    for line in rules.splitlines():
        pattern, result = line.split(" => ")
        if result == "#":
            growing_rules.add(pattern)

    return plants, growing_rules


def next_generation(plants: set[int], rules: set[str]) -> set[int]:
    if not plants:
        return set()

    next_plants: set[int] = set()

    for pot in range(min(plants) - 2, max(plants) + 3):
        pattern = "".join(
            "#" if neighbour in plants else "." for neighbour in range(pot - 2, pot + 3)
        )

        if pattern in rules:
            next_plants.add(pot)

    return next_plants


def simulate(plants: set[int], rules: set[str], generations: int) -> int:
    seen: dict[frozenset[int], tuple[int, int]] = {}
    generation = 0

    while generation < generations and plants:
        origin = min(plants)
        shape = frozenset(pot - origin for pot in plants)

        if shape in seen:
            previous_generation, previous_origin = seen[shape]

            period = generation - previous_generation
            shift = origin - previous_origin

            cycles = (generations - generation) // period

            if cycles:
                plants = {pot + cycles * shift for pot in plants}
                generation += cycles * period
                continue
        else:
            seen[shape] = (generation, origin)

        plants = next_generation(plants, rules)
        generation += 1

    return sum(plants)


def part1(data: str) -> int:
    plants, rules = parse_input(data)

    return simulate(plants, rules, 20)


def part2(data: str) -> int:
    plants, rules = parse_input(data)

    return simulate(plants, rules, 50000000000)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

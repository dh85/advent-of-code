from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path

type Ingredient = tuple[str, int]

type Reaction = tuple[int, list[Ingredient]]

type Reactions = dict[str, Reaction]


def parse_chemical(text: str) -> Ingredient:
    quantity, name = text.split()

    return name, int(quantity)


def parse_reactions(data: str) -> Reactions:
    reactions: Reactions = {}

    for line in data.strip().splitlines():
        left, right = line.split(" => ")

        name, quantity = parse_chemical(right)

        ingredients = [parse_chemical(item) for item in left.split(", ")]

        reactions[name] = (quantity, ingredients)

    return reactions


def ore_required(reactions: Reactions, fuel: int = 1) -> int:
    dependencies = {
        name: tuple(ingredient for ingredient, _ in ingredients)
        for name, (_, ingredients) in reactions.items()
    }

    order = tuple(TopologicalSorter(dependencies).static_order())

    required = Counter({"FUEL": fuel})

    # Process requirements from finished products to raw materials.
    for name in reversed(order):
        if name == "ORE" or not required[name]:
            continue

        output_quantity, ingredients = reactions[name]

        batches = (required[name] + output_quantity - 1) // output_quantity

        for ingredient, amount in ingredients:
            required[ingredient] += batches * amount

    return required["ORE"]


def max_fuel(
    reactions: Reactions,
    ore_available: int = 1_000_000_000_000,
) -> int:
    low, high = 0, 1

    # Find an upper bound that exceeds our ORE budget.
    while ore_required(reactions, high) <= ore_available:
        low = high
        high *= 2

    # Binary search for the largest affordable quantity.
    while high - low > 1:
        mid = (low + high) // 2

        if ore_required(reactions, mid) <= ore_available:
            low = mid
        else:
            high = mid

    return low


def part1(data: str) -> int:
    reactions = parse_reactions(data)

    return ore_required(reactions)


def part2(data: str) -> int:
    reactions = parse_reactions(data)

    return max_fuel(reactions)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

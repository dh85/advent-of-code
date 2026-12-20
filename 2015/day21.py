from itertools import combinations, product
from pathlib import Path

type Item = tuple[int, int, int]

# Each item is represented as (cost, damage, armor).
WEAPONS: list[Item] = [
    (8, 4, 0),
    (10, 5, 0),
    (25, 6, 0),
    (40, 7, 0),
    (74, 8, 0),
]

ARMOR: list[Item] = [
    (0, 0, 0),  # No armor
    (13, 0, 1),
    (31, 0, 2),
    (53, 0, 3),
    (75, 0, 4),
    (102, 0, 5),
]

RINGS: list[Item] = [
    (25, 1, 0),
    (50, 2, 0),
    (100, 3, 0),
    (20, 0, 1),
    (40, 0, 2),
    (80, 0, 3),
]

ring_options = [group for count in range(3) for group in combinations(RINGS, count)]


def wins(
    damage: int,
    armor: int,
    boss_hp: int,
    boss_damage: int,
    boss_armor: int,
    player_hp: int = 100,
) -> bool:
    player_hit = max(1, damage - boss_armor)
    boss_hit = max(1, boss_damage - armor)

    player_turns = (boss_hp + player_hit - 1) // player_hit
    boss_turns = (player_hp + boss_hit - 1) // boss_hit

    return player_turns <= boss_turns


def solve(data: str) -> tuple[int, int]:
    boss = {
        name: int(value)
        for name, value in (line.split(": ") for line in data.splitlines())
    }

    winning_costs: list[int] = []

    losing_costs: list[int] = []

    for weapon, armor, rings in product(WEAPONS, ARMOR, ring_options):
        items = (weapon, armor, *rings)

        cost, damage, defense = map(sum, zip(*items, strict=True))

        if wins(
            damage,
            defense,
            boss["Hit Points"],
            boss["Damage"],
            boss["Armor"],
        ):
            winning_costs.append(cost)
        else:
            losing_costs.append(cost)

    answer1 = min(winning_costs)

    return answer1, max(losing_costs)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

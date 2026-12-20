from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(eq=False)
class Group:
    army: str
    units: int
    hp: int
    attack: int
    attack_type: str
    initiative: int
    weaknesses: set[str]
    immunities: set[str]

    @property
    def power(self) -> int:
        return self.units * self.attack

    def damage_to(self, target: Group) -> int:
        if self.attack_type in target.immunities:
            return 0

        if self.attack_type in target.weaknesses:
            return self.power * 2

        return self.power


PATTERN = re.compile(
    r"(\d+) units each with (\d+) hit points"
    r"(?:\s+\(([^)]+)\))?"
    r"\s+with\s+an attack that does (\d+) (\w+) damage"
    r" at initiative (\d+)"
)


def parse_armies(data: str, boost: int = 0) -> list[Group]:
    groups: list[Group] = []

    for section in data.strip().split("\n\n"):
        header, body = section.split(":", 1)
        army = header.strip()

        if PATTERN.sub("", body).strip():
            raise ValueError("Malformed group description")

        for match in PATTERN.finditer(body):
            units, hp, traits, attack, attack_type, initiative = match.groups()

            weaknesses: set[str] = set()
            immunities: set[str] = set()

            for trait in (traits or "").split(";"):
                trait = " ".join(trait.split())

                if trait.startswith("weak to "):
                    weaknesses.update(trait[8:].split(", "))
                elif trait.startswith("immune to "):
                    immunities.update(trait[10:].split(", "))

            groups.append(
                Group(
                    army=army,
                    units=int(units),
                    hp=int(hp),
                    attack=int(attack) + (boost if army == "Immune System" else 0),
                    attack_type=attack_type,
                    initiative=int(initiative),
                    weaknesses=weaknesses,
                    immunities=immunities,
                )
            )

    return groups


def battle(data: str, boost: int = 0) -> tuple[str | None, int]:
    groups = parse_armies(data, boost)

    while len({group.army for group in groups}) > 1:
        targets: dict[Group, Group] = {}
        claimed: set[Group] = set()

        # Phase 1: Target selection
        for attacker in sorted(
            groups,
            key=lambda g: (g.power, g.initiative),
            reverse=True,
        ):
            target = max(
                (g for g in groups if g.army != attacker.army and g not in claimed),
                key=lambda g: (
                    attacker.damage_to(g),
                    g.power,
                    g.initiative,
                ),
                default=None,
            )

            if target is not None and attacker.damage_to(target) > 0:
                targets[attacker] = target
                claimed.add(target)

        # Phase 2: Attacking
        killed = 0

        for attacker in sorted(
            targets,
            key=lambda g: g.initiative,
            reverse=True,
        ):
            if attacker.units == 0:
                continue

            target = targets[attacker]

            losses = min(
                target.units,
                attacker.damage_to(target) // target.hp,
            )

            target.units -= losses
            killed += losses

        # If nobody died, combat cannot progress.
        if killed == 0:
            return None, sum(g.units for g in groups)

        groups = [g for g in groups if g.units > 0]

    winner = groups[0].army if groups else None
    survivors = sum(g.units for g in groups)

    return winner, survivors


def minimum_boost(data: str) -> tuple[int, int]:
    boost = 0

    while True:
        winner, survivors = battle(data, boost)

        if winner == "Immune System":
            return boost, survivors

        boost += 1


def part1(data: str) -> int:
    winner, survivors = battle(data)

    if winner is None:
        raise RuntimeError("Combat ended in a stalemate")

    return survivors


def part2(data: str) -> int:

    _boost, survivors = minimum_boost(data)

    return survivors


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

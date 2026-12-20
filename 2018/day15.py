from collections import deque
from dataclasses import dataclass
from pathlib import Path

Position = tuple[int, int]


@dataclass
class Unit:
    kind: str
    position: Position
    hp: int = 200
    attack: int = 3


def neighbours(position: Position) -> tuple[Position, ...]:
    y, x = position

    return (
        (y - 1, x),
        (y, x - 1),
        (y, x + 1),
        (y + 1, x),
    )


def distances(
    start: Position,
    walkable: set[Position],
) -> dict[Position, int]:
    seen = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for nxt in neighbours(current):
            if nxt in walkable and nxt not in seen:
                seen[nxt] = seen[current] + 1
                queue.append(nxt)

    return seen


def adjacent_enemies(
    unit: Unit,
    occupied: dict[Position, Unit],
) -> list[Unit]:
    return [
        enemy
        for pos in neighbours(unit.position)
        if (enemy := occupied.get(pos)) is not None and enemy.kind != unit.kind
    ]


def choose_move(
    unit: Unit,
    enemies: list[Unit],
    walkable: set[Position],
) -> Position | None:
    targets = {
        pos
        for enemy in enemies
        for pos in neighbours(enemy.position)
        if pos in walkable and pos != unit.position
    }

    if not targets:
        return None

    forward = distances(unit.position, walkable)
    reachable = targets & forward.keys()

    if not reachable:
        return None

    destination = min(
        reachable,
        key=lambda pos: (forward[pos], pos),
    )

    backward = distances(destination, walkable)

    return min(
        pos
        for pos in neighbours(unit.position)
        if backward.get(pos) == forward[destination] - 1
    )


def combat(
    diagram: str,
    elf_attack: int = 3,
    no_elf_losses: bool = False,
) -> int | None:
    floor: set[Position] = set()
    occupied: dict[Position, Unit] = {}

    for y, row in enumerate(diagram.splitlines()):
        for x, char in enumerate(row):
            if char in ".EG":
                pos = (y, x)
                floor.add(pos)

                if char in "EG":
                    occupied[pos] = Unit(
                        char,
                        pos,
                        attack=elf_attack if char == "E" else 3,
                    )

    rounds = 0

    while len({unit.kind for unit in occupied.values()}) > 1:
        acted = False

        for unit in sorted(occupied.values(), key=lambda u: u.position):
            if unit.hp <= 0:
                continue

            enemies = [enemy for enemy in occupied.values() if enemy.kind != unit.kind]

            if not enemies:
                if no_elf_losses and unit.kind != "E":
                    return None

                return rounds * sum(u.hp for u in occupied.values())

            adjacent = adjacent_enemies(unit, occupied)

            # Movement
            if not adjacent:
                walkable = (floor - occupied.keys()) | {unit.position}
                step = choose_move(unit, enemies, walkable)

                if step is not None:
                    del occupied[unit.position]
                    unit.position = step
                    occupied[step] = unit
                    acted = True

                adjacent = adjacent_enemies(unit, occupied)

            # Attack
            if adjacent:
                target = min(
                    adjacent,
                    key=lambda enemy: (enemy.hp, enemy.position),
                )

                target.hp -= unit.attack
                acted = True

                if target.hp <= 0:
                    # Immediately abandon unsuccessful Part 2 attempts.
                    if no_elf_losses and target.kind == "E":
                        return None

                    del occupied[target.position]

        rounds += 1

        if not acted:
            if no_elf_losses:
                return None

            raise RuntimeError("Stalemate")

    if no_elf_losses and not any(unit.kind == "E" for unit in occupied.values()):
        return None

    return rounds * sum(u.hp for u in occupied.values())


def minimum_elf_attack(diagram: str) -> tuple[int, int]:
    for power in range(4, 201):
        outcome = combat(
            diagram,
            elf_attack=power,
            no_elf_losses=True,
        )

        if outcome is not None:
            return power, outcome

    raise ValueError("No lossless Elf victory found")


def part1(data: str) -> int | None:
    diagram = data.strip()

    return combat(diagram)


def part2(data: str) -> int:
    diagram = data.strip()

    _power, outcome = minimum_elf_attack(diagram)

    return outcome


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

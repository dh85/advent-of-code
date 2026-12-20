from dataclasses import dataclass, replace
from heapq import heappop, heappush
from pathlib import Path

SPELLS = (
    ("Magic Missile", 53),
    ("Drain", 73),
    ("Shield", 113),
    ("Poison", 173),
    ("Recharge", 229),
)


@dataclass(frozen=True, order=True)
class State:
    hp: int
    mana: int
    boss_hp: int
    shield: int = 0
    poison: int = 0
    recharge: int = 0


def apply_effects(state: State) -> State:
    return replace(
        state,
        boss_hp=state.boss_hp - (3 if state.poison else 0),
        mana=state.mana + (101 if state.recharge else 0),
        shield=max(0, state.shield - 1),
        poison=max(0, state.poison - 1),
        recharge=max(0, state.recharge - 1),
    )


def least_mana(
    boss_hp: int,
    boss_damage: int,
    player_hp: int = 50,
    mana: int = 500,
    hard_mode: bool = False,
) -> int:
    start = State(player_hp, mana, boss_hp)

    queue = [(0, start)]
    best = {start: 0}

    while queue:
        spent, state = heappop(queue)

        if spent != best[state]:
            continue

        if state.boss_hp <= 0:
            return spent

        # Hard-mode penalty, before any effects.
        if hard_mode:
            state = replace(state, hp=state.hp - 1)

            if state.hp <= 0:
                continue

        # Start of the player's turn.
        state = apply_effects(state)

        if state.boss_hp <= 0:
            return spent

        for spell, cost in SPELLS:
            if cost > state.mana:
                continue

            # Cast a spell, rejecting already active effects.
            match spell:
                case "Magic Missile":
                    next_state = replace(
                        state,
                        boss_hp=state.boss_hp - 4,
                    )

                case "Drain":
                    next_state = replace(
                        state,
                        boss_hp=state.boss_hp - 2,
                        hp=state.hp + 2,
                    )

                case "Shield" if not state.shield:
                    next_state = replace(state, shield=6)

                case "Poison" if not state.poison:
                    next_state = replace(state, poison=6)

                case "Recharge" if not state.recharge:
                    next_state = replace(state, recharge=5)

                case _:
                    continue

            next_state = replace(
                next_state,
                mana=next_state.mana - cost,
            )

            # Boss turn, unless the spell killed the boss.
            if next_state.boss_hp > 0:
                next_state = apply_effects(next_state)

                if next_state.boss_hp > 0:
                    armor = 7 if next_state.shield else 0
                    damage = max(1, boss_damage - armor)

                    next_state = replace(
                        next_state,
                        hp=next_state.hp - damage,
                    )

            # Discard losing states.
            if next_state.hp <= 0:
                continue

            next_spent = spent + cost

            # Only retain strictly cheaper paths to a state.
            if next_state not in best or next_spent < best[next_state]:
                best[next_state] = next_spent
                heappush(queue, (next_spent, next_state))

    raise ValueError("No winning spell sequence found")


def part1(data: str) -> int:
    boss = {
        name: int(value)
        for name, value in (line.split(": ") for line in data.splitlines())
    }

    return least_mana(boss["Hit Points"], boss["Damage"])


def part2(data: str) -> int:
    boss = {
        name: int(value)
        for name, value in (line.split(": ") for line in data.splitlines())
    }

    return least_mana(boss["Hit Points"], boss["Damage"], hard_mode=True)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

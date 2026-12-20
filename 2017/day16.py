from pathlib import Path
from string import ascii_lowercase


def dance(programs: str, moves: list[str]) -> str:
    lineup = list(programs)

    for move in moves:
        match move[0]:
            case "s":
                size = int(move[1:]) % len(lineup)
                lineup = lineup[-size:] + lineup[:-size]

            case "x":
                a, b = map(int, move[1:].split("/"))
                lineup[a], lineup[b] = lineup[b], lineup[a]

            case "p":
                first, second = move[1:].split("/")
                a = lineup.index(first)
                b = lineup.index(second)
                lineup[a], lineup[b] = lineup[b], lineup[a]

    return "".join(lineup)


def repeat_dance(
    programs: str,
    moves: list[str],
    rounds: int,
) -> str:
    initial = programs
    history = [initial]

    for _ in range(rounds):
        programs = dance(programs, moves)

        if programs == initial:
            return history[rounds % len(history)]

        history.append(programs)

    return programs


moves = Path("day16.txt").read_text().strip().split(",")
programs = ascii_lowercase[:16]

# Part 1
print(dance(programs, moves))

# Part 2
print(repeat_dance(programs, moves, 1_000_000_000))

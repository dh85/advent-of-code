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


def part1(data: str) -> str:
    moves = data.strip().split(",")

    programs = ascii_lowercase[:16]

    return dance(programs, moves)


def part2(data: str) -> str:
    moves = data.strip().split(",")

    programs = ascii_lowercase[:16]

    return repeat_dance(programs, moves, 1000000000)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

from itertools import batched
from pathlib import Path

if __package__:
    from .intcode import Intcode, parse_program, run_intcode
else:
    from intcode import Intcode, parse_program, run_intcode

type Position = tuple[int, int]

EMPTY = 0

WALL = 1

BLOCK = 2

PADDLE = 3

BALL = 4


def build_screen(program: list[int]) -> dict[Position, int]:
    _, outputs = run_intcode(program)

    screen: dict[Position, int] = {}

    for x, y, tile in batched(outputs, 3, strict=True):
        screen[x, y] = tile

    return screen


def play_game(program: list[int]) -> int:
    computer = Intcode(program)
    computer.store(0, 2)

    screen: dict[Position, int] = {}
    outputs: list[int] = []

    score = 0
    ball_x = 0
    paddle_x = 0

    while not computer.halted:
        output = computer.run_until_output()

        if output is None:
            if computer.halted:
                break

            # The program is waiting for joystick input.
            joystick = (ball_x > paddle_x) - (ball_x < paddle_x)

            computer.inputs.append(joystick)
            continue

        outputs.append(output)

        if len(outputs) == 3:
            x, y, tile = outputs
            outputs.clear()

            if (x, y) == (-1, 0):
                score = tile
                continue

            screen[x, y] = tile

            if tile == BALL:
                ball_x = x
            elif tile == PADDLE:
                paddle_x = x

    if outputs:
        raise ValueError("Incomplete arcade output")

    if BLOCK in screen.values():
        raise ValueError("Game ended with blocks remaining")

    return score


def part1(data: str) -> int:
    program = parse_program(data)

    screen = build_screen(program)

    return sum(tile == BLOCK for tile in screen.values())


def part2(data: str) -> int:
    program = parse_program(data)

    return play_game(program)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

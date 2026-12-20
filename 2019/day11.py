from pathlib import Path

if __package__:
    from .intcode import Intcode, parse_program
else:
    from intcode import Intcode, parse_program

type Position = tuple[int, int]

BLACK = 0

WHITE = 1

# Up, right, down, left (clockwise).
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


def paint_hull(
    program: list[int],
    start_color: int = BLACK,
) -> tuple[dict[Position, int], set[Position]]:
    computer = Intcode(program)

    panels: dict[Position, int] = {(0, 0): start_color}
    painted: set[Position] = set()

    x, y = 0, 0
    direction = 0

    while not computer.halted:
        # Provide the current panel colour to the camera.
        computer.inputs.append(panels.get((x, y), BLACK))

        color = computer.run_until_output()

        if color is None:
            if computer.halted:
                break

            raise ValueError("Unexpected input request")

        turn = computer.run_until_output()

        if color not in (BLACK, WHITE) or turn not in (0, 1):
            raise ValueError(f"Invalid robot instructions: {color}, {turn}")

        # Paint the current panel.
        panels[x, y] = color
        painted.add((x, y))

        # Turn left or right.
        direction = (direction + (1 if turn == 1 else -1)) % 4

        # Move forward exactly one panel.
        dx, dy = DIRECTIONS[direction]
        x += dx
        y += dy

    return panels, painted


def render_hull(panels: dict[Position, int]) -> str:
    white_panels = {position for position, color in panels.items() if color == WHITE}

    if not white_panels:
        return ""

    min_x = min(x for x, _ in white_panels)
    max_x = max(x for x, _ in white_panels)
    min_y = min(y for _, y in white_panels)
    max_y = max(y for _, y in white_panels)

    return "\n".join(
        "".join("█" if (x, y) in white_panels else " " for x in range(min_x, max_x + 1))
        for y in range(min_y, max_y + 1)
    )


def part1(data: str) -> int:
    program = parse_program(data)

    _, painted = paint_hull(program, BLACK)

    return len(painted)


def part2(data: str) -> str:
    program = parse_program(data)

    panels, _ = paint_hull(program, WHITE)

    return render_hull(panels)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

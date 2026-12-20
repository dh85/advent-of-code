from pathlib import Path

if __package__:
    from .intcode import decode_ascii, encode_ascii, parse_program, run_intcode
else:
    from intcode import decode_ascii, encode_ascii, parse_program, run_intcode

type Position = tuple[int, int]

DIRECTIONS = [
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
]

SCAFFOLD = "#^v<>"


def camera_view(program: list[int]) -> str:
    _, outputs = run_intcode(program)
    return decode_ascii(outputs).rstrip("\n")


def find_scaffolds(view: str) -> set[Position]:
    return {
        (x, y)
        for y, row in enumerate(view.splitlines())
        for x, tile in enumerate(row)
        if tile in SCAFFOLD
    }


def find_intersections(scaffolds: set[Position]) -> set[Position]:
    return {
        (x, y)
        for x, y in scaffolds
        if all((x + dx, y + dy) in scaffolds for dx, dy in DIRECTIONS)
    }


def alignment_sum(scaffolds: set[Position]) -> int:
    return sum(x * y for x, y in find_intersections(scaffolds))


type Routine = tuple[str, ...]

# Clockwise, starting north.
HEADINGS = [
    (0, -1),
    (1, 0),
    (0, 1),
    (-1, 0),
]

ROBOT_HEADINGS = "^>v<"


def trace_path(view: str, scaffolds: set[Position]) -> Routine:
    x, y, direction = next(
        (x, y, ROBOT_HEADINGS.index(tile))
        for y, row in enumerate(view.splitlines())
        for x, tile in enumerate(row)
        if tile in ROBOT_HEADINGS
    )

    visited = {(x, y)}
    path: list[str] = []
    seen: set[tuple[int, int, int, int]] = set()

    while visited != scaffolds:
        state = (x, y, direction, len(visited))

        if state in seen:
            raise RuntimeError("Scaffold traversal entered a loop")

        seen.add(state)

        options: list[tuple[str, int, Position]] = []

        for turn, rotation in [("L", -1), ("R", 1)]:
            heading = (direction + rotation) % 4
            dx, dy = HEADINGS[heading]
            neighbour = (x + dx, y + dy)

            if neighbour in scaffolds:
                options.append((turn, heading, neighbour))

        if not options:
            raise RuntimeError("Unable to visit every scaffold")

        # Prefer an unvisited scaffold when both turns are available.
        turn, direction, _ = min(
            options,
            key=lambda option: option[2] in visited,
        )

        dx, dy = HEADINGS[direction]
        steps = 0

        while (x + dx, y + dy) in scaffolds:
            x += dx
            y += dy
            steps += 1
            visited.add((x, y))

        path.extend((turn, str(steps)))

    return tuple(path)


FUNCTION_NAMES = ("A", "B", "C")


def compress_path(path: Routine) -> tuple[str, ...]:
    if not path:
        raise ValueError("Movement path is empty")

    def search(
        index: int,
        routines: tuple[Routine, ...],
        main: Routine,
    ) -> tuple[str, ...] | None:
        if len(",".join(main)) > 20:
            return None

        if index == len(path):
            # Supply valid definitions for any unused functions.
            padded = routines + (routines[0],) * (3 - len(routines))

            return (
                ",".join(main),
                *(",".join(routine) for routine in padded),
            )

        # Try matching an existing movement function.
        for name, routine in zip(FUNCTION_NAMES, routines, strict=False):
            if path[index : index + len(routine)] == routine:
                result = search(
                    index + len(routine),
                    routines,
                    (*main, name),
                )

                if result is not None:
                    return result

        if len(routines) == 3:
            return None

        # Find possible definitions for the next function.
        candidates: list[Routine] = []

        for end in range(index + 2, len(path) + 1, 2):
            candidate = path[index:end]

            if len(",".join(candidate)) > 20:
                break

            candidates.append(candidate)

        name = FUNCTION_NAMES[len(routines)]

        # Try longer functions first.
        for candidate in reversed(candidates):
            result = search(
                index + len(candidate),
                (*routines, candidate),
                (*main, name),
            )

            if result is not None:
                return result

        return None

    result = search(0, (), ())

    if result is None:
        raise ValueError("No valid movement routine found")

    return result


def collect_dust(
    program: list[int],
    routines: tuple[str, ...],
) -> int:
    memory = program.copy()
    memory[0] = 2

    instructions = "\n".join((*routines, "n")) + "\n"
    inputs = encode_ascii(instructions)

    _, outputs = run_intcode(memory, inputs)

    if not outputs or outputs[-1] <= 255:
        raise RuntimeError("No dust collection result received")

    return outputs[-1]


def part1(data: str) -> int:
    program = parse_program(data)

    view = camera_view(program)

    scaffolds = find_scaffolds(view)

    return alignment_sum(scaffolds)


def part2(data: str, *, verbose: bool = False) -> int:
    program = parse_program(data)

    view = camera_view(program)

    scaffolds = find_scaffolds(view)

    path = trace_path(view, scaffolds)

    routines = compress_path(path)

    if verbose:
        print(f"Main: {routines[0]}")
        print(f"A:    {routines[1]}")
        print(f"B:    {routines[2]}")
        print(f"C:    {routines[3]}")

    return collect_dust(program, routines)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data, verbose=True)}")

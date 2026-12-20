import re
from pathlib import Path

if __package__:
    from .intcode import Intcode, decode_ascii, encode_ascii, parse_program
else:
    from intcode import Intcode, decode_ascii, encode_ascii, parse_program

OPPOSITE = {
    "north": "south",
    "south": "north",
    "east": "west",
    "west": "east",
}

UNSAFE_ITEMS = {
    "escape pod",
    "giant electromagnet",
    "infinite loop",
    "molten lava",
    "photons",
}

CHECKPOINT = "Security Checkpoint"


def read_output(computer: Intcode) -> str:
    output: list[int] = []

    while (value := computer.run_until_output()) is not None:
        output.append(value)

    return decode_ascii(output)


def send_command(computer: Intcode, command: str) -> str:
    computer.inputs.extend(encode_ascii(command + "\n"))
    return read_output(computer)


def parse_section(text: str, heading: str) -> list[str]:
    lines = text.splitlines()

    if heading not in lines:
        return []

    start = lines.index(heading) + 1
    entries: list[str] = []

    for line in lines[start:]:
        if not line.startswith("- "):
            break

        entries.append(line[2:])

    return entries


def parse_room(text: str) -> tuple[str, list[str], list[str]]:
    matches = list(re.finditer(r"^== (.+) ==$", text, re.MULTILINE))

    if not matches:
        raise ValueError(f"No room found in response:\n{text}")

    match = matches[-1]
    description = text[match.end() :]

    return (
        match.group(1),
        parse_section(description, "Doors here lead:"),
        parse_section(description, "Items here:"),
    )


def read_password(text: str) -> str | None:
    match = re.search(r"typing (\d+) on the keypad", text)

    return match.group(1) if match else None


def solve(program: list[int]) -> str:
    computer = Intcode(program)

    visited: set[str] = set()
    inventory: set[str] = set()

    checkpoint_path: tuple[str, ...] | None = None
    pressure_direction: str | None = None

    def explore(
        description: str,
        path: tuple[str, ...],
    ) -> str | None:
        nonlocal checkpoint_path, pressure_direction

        room, doors, items = parse_room(description)
        visited.add(room)

        if room == CHECKPOINT:
            checkpoint_path = path

        # Collect safe items.
        for item in items:
            if item in UNSAFE_ITEMS:
                continue

            response = send_command(computer, f"take {item}")

            if f"You take the {item}." not in response:
                raise RuntimeError(f"Unable to collect {item}")

            inventory.add(item)

        # Explore every available direction.
        for direction in doors:
            if path and direction == OPPOSITE[path[-1]]:
                continue

            response = send_command(computer, direction)

            if password := read_password(response):
                return password

            # An unsuccessful crossing returns us to the checkpoint.
            if "Alert!" in response and room == CHECKPOINT:
                pressure_direction = direction
                continue

            next_room, _, _ = parse_room(response)

            if next_room not in visited:
                password = explore(
                    response,
                    (*path, direction),
                )

                if password is not None:
                    return password

            # Return to the room from which we started.
            send_command(computer, OPPOSITE[direction])

        return None

    initial_description = read_output(computer)

    # Explore the entire ship.
    if password := explore(initial_description, ()):
        return password

    if checkpoint_path is None or pressure_direction is None:
        raise RuntimeError("Security checkpoint not found")

    # DFS has returned the droid to its starting room.
    # Follow the recorded route back to the checkpoint.
    for direction in checkpoint_path:
        send_command(computer, direction)

    items = sorted(inventory)
    full_mask = (1 << len(items)) - 1

    # Try every inventory combination using Gray code.
    for step in range(1 << len(items)):
        mask = full_mask ^ (step ^ (step >> 1))

        wanted = {item for i, item in enumerate(items) if mask & (1 << i)}

        for item in sorted(inventory - wanted):
            send_command(computer, f"drop {item}")

        for item in sorted(wanted - inventory):
            send_command(computer, f"take {item}")

        inventory = wanted

        response = send_command(computer, pressure_direction)

        if password := read_password(response):
            return password

        if "Alert!" not in response:
            raise RuntimeError(f"Unexpected checkpoint response:\n{response}")

    raise ValueError("No valid inventory combination found")


def part1(data: str) -> str:
    program = parse_program(data)

    return solve(program)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")

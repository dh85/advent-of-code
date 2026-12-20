import re
from pathlib import Path

Rule = tuple[int, int, str]
Rules = dict[tuple[str, int], Rule]


def parse_blueprint(data: str) -> tuple[str, int, Rules]:
    header, *blocks = data.strip().split("\n\n")

    state, = re.findall(r"Begin in state (\w+)\.", header)
    steps, = re.findall(r"after (\d+) steps", header)

    rules: Rules = {}

    for block in blocks:
        name, = re.findall(r"In state (\w+):", block)

        instructions = re.findall(
            r"If the current value is ([01]):\s+"
            r"- Write the value ([01])\.\s+"
            r"- Move one slot to the (left|right)\.\s+"
            r"- Continue with state (\w+)\.",
            block,
        )

        for current, write, move, next_state in instructions:
            rules[name, int(current)] = (
                int(write),
                1 if move == "right" else -1,
                next_state,
            )

    return state, int(steps), rules


def diagnostic_checksum(
    state: str,
    steps: int,
    rules: Rules,
) -> int:
    tape: set[int] = set()
    cursor = 0

    for _ in range(steps):
        write, move, state = rules[state, int(cursor in tape)]

        if write:
            tape.add(cursor)
        else:
            tape.discard(cursor)

        cursor += move

    return len(tape)


blueprint = Path("day25.txt").read_text()

state, steps, rules = parse_blueprint(blueprint)

print(diagnostic_checksum(state, steps, rules))

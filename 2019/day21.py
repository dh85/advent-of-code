from pathlib import Path
from typing import Literal

from intcode import run_intcode


def run_springdroid(
    program: list[int],
    instructions: list[str],
    mode: Literal["WALK", "RUN"] = "WALK",
) -> int:
    if len(instructions) > 15:
        raise ValueError("Springscript exceeds instruction limit")

    script = "\n".join([*instructions, mode]) + "\n"
    inputs = list(map(ord, script))

    _, outputs = run_intcode(program, inputs)

    if outputs and outputs[-1] > 255:
        return outputs[-1]

    print("".join(map(chr, outputs)))
    raise RuntimeError("Springdroid failed to cross the hull")


program = [
    int(value)
    for value in Path("day21.txt").read_text().strip().split(",")
]

walk_instructions = [
    "OR A J",
    "AND B J",
    "AND C J",
    "NOT J J",
    "AND D J",
]

run_instructions = [
    *walk_instructions,
    "OR E T",
    "OR H T",
    "AND T J",
]

print(f"Part 1: {run_springdroid(program, walk_instructions)}")

print(
    f"Part 2: {run_springdroid(program, run_instructions, 'RUN')}"
)

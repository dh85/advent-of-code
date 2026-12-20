from pathlib import Path
from typing import Literal

if __package__:
    from .intcode import decode_ascii, encode_ascii, parse_program, run_intcode
else:
    from intcode import decode_ascii, encode_ascii, parse_program, run_intcode


def run_springdroid(
    program: list[int],
    instructions: list[str],
    mode: Literal["WALK", "RUN"] = "WALK",
) -> int:
    if len(instructions) > 15:
        raise ValueError("Springscript exceeds instruction limit")

    script = "\n".join([*instructions, mode]) + "\n"
    inputs = encode_ascii(script)

    _, outputs = run_intcode(program, inputs)

    if outputs and outputs[-1] > 255:
        return outputs[-1]

    print(decode_ascii(outputs))
    raise RuntimeError("Springdroid failed to cross the hull")


def part1(data: str) -> int:
    program = parse_program(data)

    walk_instructions = [
        "OR A J",
        "AND B J",
        "AND C J",
        "NOT J J",
        "AND D J",
    ]

    return run_springdroid(program, walk_instructions)


def part2(data: str) -> int:
    program = parse_program(data)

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

    return run_springdroid(program, run_instructions, "RUN")


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

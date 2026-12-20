from pathlib import Path

from intcode import run_intcode


def boost(program: list[int], mode: int) -> int:
    _, outputs = run_intcode(program, [mode])

    if len(outputs) != 1:
        raise ValueError(f"Unexpected BOOST output: {outputs}")

    return outputs[0]


program = list(
    map(int, Path("day09.txt").read_text().strip().split(","))
)

# Part 1
print(boost(program, 1))

# Part 2
print(boost(program, 2))

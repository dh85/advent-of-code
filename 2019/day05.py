from pathlib import Path

from intcode import run_intcode


def diagnostic_code(program: list[int], system_id: int) -> int:
    _, outputs = run_intcode(program, [system_id])

    if not outputs:
        raise ValueError("No diagnostic output produced")

    if any(outputs[:-1]):
        raise ValueError(f"Diagnostic tests failed: {outputs[:-1]}")

    return outputs[-1]


program = list(
    map(int, Path("day05.txt").read_text().strip().split(","))
)

# Part 1
print(diagnostic_code(program, 1))

# Part 2
print(diagnostic_code(program, 5))

from collections import defaultdict
from fractions import Fraction
from pathlib import Path

type Point = tuple[Fraction, Fraction]

type Row = dict[str, Fraction]

type Equation = tuple[Row, Point]

type Basis = dict[str, Equation]


def parse_point(value: str) -> Point:
    x, y = value.split(",")
    return Fraction(x), Fraction(y)


def parse_equations(lines: list[str]) -> list[Equation]:
    equations: list[Equation] = []

    for line in lines:
        name, instruction = line.split(" is ", 1)

        match instruction.split():
            case ["at", point]:
                terms = [(name, 1)]
                rhs = parse_point(point)

            case [offset, "from", reference]:
                terms = [(name, 1), (reference, -1)]
                rhs = parse_point(offset)

            case ["between", first, "and", second]:
                terms = [(name, 2), (first, -1), (second, -1)]
                rhs = (Fraction(0), Fraction(0))

            case _:
                raise ValueError(f"Invalid instruction: {line}")

        coefficients: Row = defaultdict(Fraction)

        for variable, coefficient in terms:
            coefficients[variable] += coefficient

        equations.append(
            (
                {v: c for v, c in coefficients.items() if c},
                rhs,
            )
        )

    return equations


def relevant_equations(
    equations: list[Equation],
    target: str,
) -> list[Equation]:
    by_variable: dict[str, list[int]] = defaultdict(list)

    for i, (coefficients, _) in enumerate(equations):
        for variable in coefficients:
            by_variable[variable].append(i)

    pending = [target]
    visited = {target}
    selected: set[int] = set()

    while pending:
        variable = pending.pop()

        for i in by_variable[variable]:
            if i in selected:
                continue

            selected.add(i)

            for other in equations[i][0]:
                if other not in visited:
                    visited.add(other)
                    pending.append(other)

    return sorted(
        (equations[i] for i in selected),
        key=lambda equation: len(equation[0]),
    )


def reduce_equation(
    row: Row,
    rhs: Point,
    basis: Basis,
) -> Equation:
    row = row.copy()

    while row:
        pivot = min(row)

        if pivot not in basis:
            break

        existing, existing_rhs = basis[pivot]
        factor = row[pivot]

        for variable, coefficient in existing.items():
            value = row.get(variable, Fraction(0)) - factor * coefficient

            if value:
                row[variable] = value
            else:
                row.pop(variable, None)

        rhs = (
            rhs[0] - factor * existing_rhs[0],
            rhs[1] - factor * existing_rhs[1],
        )

    return row, rhs


def locate(equations: list[Equation], target: str) -> Point:
    basis: Basis = {}

    for row, rhs in relevant_equations(equations, target):
        row, rhs = reduce_equation(row, rhs, basis)

        if not row:
            if any(rhs):
                raise ValueError("Inconsistent equations")
            continue

        pivot = min(row)
        factor = row[pivot]

        basis[pivot] = (
            {v: c / factor for v, c in row.items()},
            (rhs[0] / factor, rhs[1] / factor),
        )

    # Reduce the target using the solved system.
    remaining, rhs = reduce_equation(
        {target: Fraction(1)},
        (Fraction(0), Fraction(0)),
        basis,
    )

    if remaining:
        raise ValueError(f"{target} cannot be uniquely determined")

    return -rhs[0], -rhs[1]


def part1(data: str) -> str:
    equations = parse_equations(data.splitlines())

    x, y = locate(equations, "SHOVEL")

    return f"{x},{y}"


def part2(data: str) -> str:
    equations = parse_equations(data.splitlines())

    x, y = locate(equations, "X")

    return f"{x},{y}"


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

import re
from pathlib import Path

type Rule = tuple[str, str]


def replacements(
    molecule: str,
    rules: list[Rule],
) -> set[str]:
    results: set[str] = set()

    for source, target in rules:
        start = 0

        while (index := molecule.find(source, start)) != -1:
            results.add(molecule[:index] + target + molecule[index + len(source) :])

            start = index + 1

    return results


TOKEN = re.compile(r"[A-Z][a-z]?|e")


def weight(molecule: str) -> int:
    tokens = TOKEN.findall(molecule)

    return len(tokens) - tokens.count("Rn") - tokens.count("Ar") - 2 * tokens.count("Y")


def minimum_steps(molecule: str, rules: list[Rule]) -> int:
    if molecule == "e":
        return 0

    # Validate that the rules operate on individual tokens.
    symbols = set(TOKEN.findall(molecule))

    for source, target in rules:
        source_tokens = TOKEN.findall(source)
        target_tokens = TOKEN.findall(target)

        if (
            len(source_tokens) != 1
            or "".join(source_tokens) != source
            or "".join(target_tokens) != target
            or "e" in target_tokens
        ):
            raise ValueError("Unsupported replacement grammar")

        symbols.update(source_tokens)
        symbols.update(target_tokens)

    # Ensure no rule can match inside another element token.
    if any(
        source != symbol and source in symbol
        for source, _ in rules
        for symbol in symbols
    ):
        raise ValueError("Rules can match inside element tokens")

    initial_weights = {weight(target) for source, target in rules if source == "e"}

    increments = {
        weight(target) - weight(source) for source, target in rules if source != "e"
    }

    if len(initial_weights) != 1 or len(increments) != 1:
        raise ValueError("Replacement weights are not uniform")

    initial_weight = initial_weights.pop()
    increment = increments.pop()

    if increment <= 0:
        raise ValueError("Expected a positive weight increase")

    steps, remainder = divmod(
        weight(molecule) - initial_weight,
        increment,
    )

    if steps < 0 or remainder:
        raise ValueError("Molecule has an incompatible weight")

    return steps + 1


def parse_input(data: str) -> tuple[str, list[Rule]]:
    rules_text, molecule = data.strip().split("\n\n")

    rules: list[Rule] = []

    for line in rules_text.splitlines():
        source, target = line.split(" => ")
        rules.append((source, target))

    return molecule, rules


def part1(data: str) -> int:
    molecule, rules = parse_input(data)

    return len(replacements(molecule, rules))


def part2(data: str) -> int:
    molecule, rules = parse_input(data)

    return minimum_steps(molecule, rules)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

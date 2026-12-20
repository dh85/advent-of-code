from collections import Counter
from functools import cache
from pathlib import Path

Pattern = tuple[str, ...]


def rotate(pattern: Pattern) -> Pattern:
    return tuple("".join(row) for row in zip(*pattern[::-1], strict=False))


def flip(pattern: Pattern) -> Pattern:
    return tuple(row[::-1] for row in pattern)


def parse_rules(data: str) -> dict[Pattern, Pattern]:
    rules: dict[Pattern, Pattern] = {}

    for line in data.splitlines():
        source, target = line.split(" => ")
        pattern = tuple(source.split("/"))
        output = tuple(target.split("/"))

        for _ in range(4):
            rules[pattern] = output
            rules[flip(pattern)] = output
            pattern = rotate(pattern)

    return rules


def enhance(grid: Pattern, rules: dict[Pattern, Pattern]) -> Pattern:
    size = len(grid)
    block_size = 2 if size % 2 == 0 else 3
    output_size = block_size + 1

    result: list[str] = []

    for y in range(0, size, block_size):
        rows = [""] * output_size

        for x in range(0, size, block_size):
            block = tuple(grid[y + dy][x : x + block_size] for dy in range(block_size))

            enhanced = rules[block]

            for i, row in enumerate(enhanced):
                rows[i] += row

        result.extend(rows)

    return tuple(result)


def fractal_art(rules: dict[Pattern, Pattern], iterations: int) -> int:
    @cache
    def expand(pattern: Pattern) -> Counter[Pattern]:
        grid = pattern

        for _ in range(3):
            grid = enhance(grid, rules)

        return Counter(
            tuple(grid[y + dy][x : x + 3] for dy in range(3))
            for y in range(0, 9, 3)
            for x in range(0, 9, 3)
        )

    counts: Counter[Pattern] = Counter(
        {
            (".#.", "..#", "###"): 1,
        }
    )

    cycles, remainder = divmod(iterations, 3)

    for _ in range(cycles):
        next_counts: Counter[Pattern] = Counter()

        for pattern, count in counts.items():
            for output, occurrences in expand(pattern).items():
                next_counts[output] += count * occurrences

        counts = next_counts

    total = 0

    for pattern, count in counts.items():
        for _ in range(remainder):
            pattern = enhance(pattern, rules)

        total += count * sum(row.count("#") for row in pattern)

    return total


def part1(data: str) -> int:
    rules = parse_rules(data)

    return fractal_art(rules, 5)


def part2(data: str) -> int:
    rules = parse_rules(data)

    return fractal_art(rules, 18)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

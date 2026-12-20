from pathlib import Path


def fuel_required(mass: int) -> int:
    return max(0, mass // 3 - 2)


def total_fuel_required(mass: int) -> int:
    total = 0

    while (mass := fuel_required(mass)) > 0:
        total += mass

    return total


def part1(data: str) -> int:
    masses = [int(line) for line in data.splitlines()]

    return sum(fuel_required(mass) for mass in masses)


def part2(data: str) -> int:
    masses = [int(line) for line in data.splitlines()]

    return sum(total_fuel_required(mass) for mass in masses)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

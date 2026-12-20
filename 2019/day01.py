from pathlib import Path


def fuel_required(mass: int) -> int:
    return max(0, mass // 3 - 2)


def total_fuel_required(mass: int) -> int:
    total = 0

    while (mass := fuel_required(mass)) > 0:
        total += mass

    return total


masses = [
    int(line)
    for line in Path("day01.txt").read_text().splitlines()
]

# Part 1
print(sum(fuel_required(mass) for mass in masses))

# Part 2
print(sum(total_fuel_required(mass) for mass in masses))

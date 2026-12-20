from pathlib import Path


def power_level(x: int, y: int, serial: int) -> int:
    rack_id = x + 10
    power = (rack_id * y + serial) * rack_id

    return power // 100 % 10 - 5


def build_grid(serial: int, size: int = 300) -> list[list[int]]:
    grid = [[0] * (size + 1) for _ in range(size + 1)]

    for y in range(1, size + 1):
        row_sum = 0

        for x in range(1, size + 1):
            row_sum += power_level(x, y, serial)
            grid[y][x] = grid[y - 1][x] + row_sum

    return grid


def best_square(
    grid: list[list[int]],
    size: int,
) -> tuple[int, int, int]:
    grid_size = len(grid) - 1

    if not 1 <= size <= grid_size:
        raise ValueError("Invalid square size")

    best_power = -5 * size * size - 1
    best_x = best_y = 0

    for y in range(1, grid_size - size + 2):
        top = grid[y - 1]
        bottom = grid[y + size - 1]

        for x in range(1, grid_size - size + 2):
            right = x + size - 1

            power = bottom[right] - top[right] - bottom[x - 1] + top[x - 1]

            if power > best_power:
                best_power = power
                best_x, best_y = x, y

    return best_x, best_y, best_power


def best_any_square(
    grid: list[list[int]],
) -> tuple[int, int, int, int]:
    grid_size = len(grid) - 1

    best_x = best_y = best_size = 0
    best_power = -5 * grid_size**2 - 1

    for size in range(1, grid_size + 1):
        x, y, power = best_square(grid, size)

        if power > best_power:
            best_x, best_y, best_size = x, y, size
            best_power = power

    return best_x, best_y, best_size, best_power


def part1(data: str) -> str:
    serial = int(data)

    grid = build_grid(serial)

    x, y, _ = best_square(grid, 3)

    return f"{x},{y}"


def part2(data: str) -> str:
    serial = int(data)

    grid = build_grid(serial)

    x, y, size, _ = best_any_square(grid)

    return f"{x},{y},{size}"


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

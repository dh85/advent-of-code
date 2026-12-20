from pathlib import Path

SIZE = 5

TILES = SIZE * SIZE

DIRECTIONS = [
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
]


def parse_layout(data: str) -> int:
    return sum(
        1 << index
        for index, tile in enumerate("".join(data.splitlines()))
        if tile == "#"
    )


def build_neighbour_masks() -> list[int]:
    masks: list[int] = []

    for index in range(TILES):
        x = index % SIZE
        y = index // SIZE

        mask = 0

        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy

            if 0 <= nx < SIZE and 0 <= ny < SIZE:
                mask |= 1 << (ny * SIZE + nx)

        masks.append(mask)

    return masks


NEIGHBOUR_MASKS = build_neighbour_masks()


def evolve(layout: int) -> int:
    result = 0

    for index, neighbours in enumerate(NEIGHBOUR_MASKS):
        adjacent = (layout & neighbours).bit_count()
        occupied = bool(layout & (1 << index))

        if adjacent == 1 or (not occupied and adjacent == 2):
            result |= 1 << index

    return result


def first_repeated_layout(layout: int) -> int:
    seen: set[int] = set()

    while layout not in seen:
        seen.add(layout)
        layout = evolve(layout)

    return layout


type RecursiveMasks = tuple[int, int, int]

type Levels = dict[int, int]

CENTRE = SIZE // 2

CENTRE_INDEX = CENTRE * SIZE + CENTRE


def build_recursive_masks() -> list[RecursiveMasks]:
    masks: list[RecursiveMasks] = []

    for index in range(TILES):
        outer = current = inner = 0

        if index == CENTRE_INDEX:
            masks.append((0, 0, 0))
            continue

        x = index % SIZE
        y = index // SIZE

        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy

            if not (0 <= nx < SIZE and 0 <= ny < SIZE):
                # Moving beyond the grid enters the outer level.
                ox = CENTRE + dx
                oy = CENTRE + dy
                outer |= 1 << (oy * SIZE + ox)

            elif (nx, ny) == (CENTRE, CENTRE):
                # Moving into the centre enters the inner level.
                for i in range(SIZE):
                    if dx == 1:
                        ix, iy = 0, i
                    elif dx == -1:
                        ix, iy = SIZE - 1, i
                    elif dy == 1:
                        ix, iy = i, 0
                    else:
                        ix, iy = i, SIZE - 1

                    inner |= 1 << (iy * SIZE + ix)

            else:
                # Ordinary neighbour on the current level.
                current |= 1 << (ny * SIZE + nx)

        masks.append((outer, current, inner))

    return masks


RECURSIVE_MASKS = build_recursive_masks()


def evolve_recursive(levels: Levels) -> Levels:
    result: Levels = {}

    if not levels:
        return result

    for depth in range(min(levels) - 1, max(levels) + 2):
        outer = levels.get(depth - 1, 0)
        current = levels.get(depth, 0)
        inner = levels.get(depth + 1, 0)

        layout = 0

        for index, masks in enumerate(RECURSIVE_MASKS):
            if index == CENTRE_INDEX:
                continue

            outer_mask, current_mask, inner_mask = masks

            adjacent = (
                (outer & outer_mask).bit_count()
                + (current & current_mask).bit_count()
                + (inner & inner_mask).bit_count()
            )

            occupied = bool(current & (1 << index))

            if adjacent == 1 or (not occupied and adjacent == 2):
                layout |= 1 << index

        if layout:
            result[depth] = layout

    return result


def count_recursive_bugs(
    layout: int,
    minutes: int = 200,
) -> int:
    layout &= ~(1 << CENTRE_INDEX)
    levels: Levels = {0: layout}

    for _ in range(minutes):
        levels = evolve_recursive(levels)

    return sum(layout.bit_count() for layout in levels.values())


def part1(data: str) -> int:
    layout = parse_layout(data)

    return first_repeated_layout(layout)


def part2(data: str) -> int:
    layout = parse_layout(data)

    return count_recursive_bugs(layout)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

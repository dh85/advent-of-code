from dataclasses import dataclass
from pathlib import Path

type Position = tuple[int, int]

# Up, right, down, left (clockwise)
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


@dataclass
class Cart:
    x: int
    y: int
    direction: int
    next_turn: int = 0

    @property
    def position(self) -> Position:
        return self.x, self.y

    def move(self, tracks: dict[Position, str]) -> None:
        dx, dy = DIRECTIONS[self.direction]

        self.x += dx
        self.y += dy

        track = tracks[self.position]

        match track:
            case "/":
                self.direction ^= 1

            case "\\":
                self.direction ^= 3

            case "+":
                self.direction = (self.direction + self.next_turn - 1) % 4

                self.next_turn = (self.next_turn + 1) % 3


def parse_input(data: str) -> tuple[dict[Position, str], list[Cart]]:
    tracks: dict[Position, str] = {}
    carts: list[Cart] = []

    for y, line in enumerate(data.splitlines()):
        for x, char in enumerate(line):
            if char in "^>v<":
                direction = "^>v<".index(char)

                carts.append(Cart(x, y, direction))
                tracks[x, y] = "|" if direction % 2 == 0 else "-"

            elif char != " ":
                tracks[x, y] = char

    return tracks, carts


def first_crash(
    tracks: dict[Position, str],
    carts: list[Cart],
) -> Position:
    occupied = {cart.position for cart in carts}

    while True:
        for cart in sorted(carts, key=lambda c: (c.y, c.x)):
            occupied.remove(cart.position)

            cart.move(tracks)

            if cart.position in occupied:
                return cart.position

            occupied.add(cart.position)


def last_cart(
    tracks: dict[Position, str],
    carts: list[Cart],
) -> Position:
    occupied = {cart.position: cart for cart in carts}

    while len(occupied) > 1:
        for cart in sorted(
            occupied.values(),
            key=lambda c: (c.y, c.x),
        ):
            # Skip carts destroyed earlier in this tick.
            if occupied.get(cart.position) is not cart:
                continue

            del occupied[cart.position]

            cart.move(tracks)

            if cart.position in occupied:
                # Both carts are removed immediately.
                del occupied[cart.position]
            else:
                occupied[cart.position] = cart

    if not occupied:
        raise ValueError("No surviving carts")

    return next(iter(occupied))


def part1(data: str) -> str:
    x, y = first_crash(*parse_input(data))

    return f"{x},{y}"


def part2(data: str) -> str:

    x, y = last_cart(*parse_input(data))

    return f"{x},{y}"


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

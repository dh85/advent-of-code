from pathlib import Path


def solve(data: str) -> tuple[int, int]:
    paper = 0

    ribbon = 0

    for line in data.splitlines():
        a, b, c = sorted(map(int, line.split("x")))

        # Part 1: Surface area + smallest face
        paper += 3 * a * b + 2 * b * c + 2 * a * c

        # Part 2: Smallest perimeter + volume
        ribbon += 2 * (a + b) + a * b * c

    answer1 = paper

    return answer1, ribbon


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

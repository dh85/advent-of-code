from pathlib import Path


def solve(data: str) -> tuple[int, int]:
    initial = data.strip()
    width = len(initial)
    mask = (1 << width) - 1
    traps = int(initial.replace(".", "0").replace("^", "1"), 2)
    safe = 0
    answer1 = 0
    for row in range(1, 400_001):
        safe += width - traps.bit_count()
        if row == 40:
            answer1 = safe
        traps = ((traps << 1) ^ (traps >> 1)) & mask
    return answer1, safe


if __name__ == "__main__":
    answer1, answer2 = solve(Path(__file__).with_suffix(".txt").read_text())
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

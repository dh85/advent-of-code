from pathlib import Path


def process_stream(stream: str) -> tuple[int, int]:
    depth = 0
    score = 0
    garbage_count = 0
    in_garbage = False
    cancel_next = False

    for char in stream:
        if cancel_next:
            cancel_next = False
            continue

        if in_garbage:
            if char == "!":
                cancel_next = True
            elif char == ">":
                in_garbage = False
            else:
                garbage_count += 1
        elif char == "<":
            in_garbage = True
        elif char == "{":
            depth += 1
            score += depth
        elif char == "}":
            depth -= 1

    return score, garbage_count


def solve(data: str) -> tuple[int, int]:
    stream = data.strip()

    part1, part2 = process_stream(stream)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

from pathlib import Path


def decompressed_length(
    data: str,
    recursive: bool = False,
) -> int:
    def measure(start: int, stop: int) -> int:
        length = 0
        i = start

        while i < stop:
            if data[i] != "(":
                length += 1
                i += 1
                continue

            end = data.index(")", i, stop)
            amount, repeats = map(int, data[i + 1 : end].split("x"))

            section_start = end + 1
            section_end = section_start + amount

            if recursive:
                length += measure(section_start, section_end) * repeats
            else:
                length += amount * repeats

            i = section_end

        return length

    return measure(0, len(data))


def part1(data: str) -> int:
    data = "".join(data.split())

    return decompressed_length(data)


def part2(data: str) -> int:
    data = "".join(data.split())

    return decompressed_length(data, recursive=True)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

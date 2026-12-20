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
            amount, repeats = map(int, data[i + 1:end].split("x"))

            section_start = end + 1
            section_end = section_start + amount

            if recursive:
                length += measure(section_start, section_end) * repeats
            else:
                length += amount * repeats

            i = section_end

        return length

    return measure(0, len(data))


data = "".join(Path("day09.txt").read_text().split())

# Part 1
print(decompressed_length(data))

# Part 2
print(decompressed_length(data, recursive=True))

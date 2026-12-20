from pathlib import Path


def dragon_checksum(seed: str, size: int) -> str:
    lengths = [len(seed)]

    while lengths[-1] < size:
        lengths.append(2 * lengths[-1] + 1)

    prefix = [0]

    for bit in seed:
        prefix.append(prefix[-1] ^ int(bit))

    def parity(n: int) -> int:
        result = 0

        for previous in reversed(lengths[:-1]):
            if n > previous:
                extra = n - previous - 1

                result ^= extra & 1
                n = previous - extra

        return result ^ prefix[n]

    block = size & -size

    return "".join(
        str(
            parity(i)
            ^ parity(i + block)
            ^ int(block > 1)
        )
        for i in range(0, size, block)
    )


seed = Path("day16.txt").read_text().strip()

# Part 1
print(dragon_checksum(seed, 272))

# Part 2
print(dragon_checksum(seed, 35_651_584))

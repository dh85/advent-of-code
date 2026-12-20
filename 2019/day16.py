from itertools import accumulate
from pathlib import Path


def fft_phase(signal: list[int]) -> list[int]:
    size = len(signal)
    prefix = list(accumulate(signal, initial=0))
    result: list[int] = []

    for width in range(1, size + 1):
        total = 0

        for start in range(width - 1, size, 4 * width):
            # Add the block of 1s.
            end = min(start + width, size)
            total += prefix[end] - prefix[start]

            # Subtract the block of -1s.
            negative = start + 2 * width

            if negative < size:
                end = min(negative + width, size)
                total -= prefix[end] - prefix[negative]

        result.append(abs(total) % 10)

    return result


def fft(signal: list[int], phases: int = 100) -> str:
    for _ in range(phases):
        signal = fft_phase(signal)

    return "".join(map(str, signal[:8]))

def decode_message(
    signal: list[int],
    repeats: int = 10_000,
    phases: int = 100,
) -> str:
    offset = int("".join(map(str, signal[:7])))
    size = len(signal) * repeats

    if not size // 2 <= offset <= size - 8:
        raise ValueError("Message offset outside supported range")

    tail = bytearray(
        signal[i % len(signal)]
        for i in range(offset, size)
    )

    for _ in range(phases):
        total = 0

        for i in range(len(tail) - 1, -1, -1):
            total = (total + tail[i]) % 10
            tail[i] = total

    return "".join(map(str, tail[:8]))


signal = list(map(int, Path("day16.txt").read_text().strip()))

print(fft(signal))
print(decode_message(signal))

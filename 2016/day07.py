import re
from pathlib import Path


def has_abba(text: str) -> bool:
    return any(
        a == d and b == c and a != b
        for a, b, c, d in zip(text, text[1:], text[2:], text[3:], strict=False)
    )


def aba_pairs(sequences: list[str]) -> set[tuple[str, str]]:
    return {
        (a, b)
        for text in sequences
        for a, b, c in zip(text, text[1:], text[2:], strict=False)
        if a == c and a != b
    }


def supports_tls(
    supernet: list[str],
    hypernet: list[str],
) -> bool:
    return not any(map(has_abba, hypernet)) and any(map(has_abba, supernet))


def supports_ssl(
    supernet: list[str],
    hypernet: list[str],
) -> bool:
    abas = aba_pairs(supernet)
    babs = {(b, a) for a, b in aba_pairs(hypernet)}

    return not abas.isdisjoint(babs)


def solve(data: str) -> tuple[int, int]:
    part1 = part2 = 0

    for address in data.splitlines():
        parts = re.split(r"[\[\]]", address)

        supernet = parts[::2]
        hypernet = parts[1::2]

        part1 += supports_tls(supernet, hypernet)
        part2 += supports_ssl(supernet, hypernet)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

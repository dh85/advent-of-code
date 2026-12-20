import re
from pathlib import Path

REQUIRED_FIELDS = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}


def parse_passports(data: str) -> list[dict[str, str]]:
    return [
        dict(field.split(":", 1) for field in passport.split())
        for passport in data.strip().split("\n\n")
    ]


def part1(data: str) -> int:
    return sum(passport.keys() >= REQUIRED_FIELDS for passport in parse_passports(data))


def valid_year(value: str, minimum: int, maximum: int) -> bool:
    return bool(re.fullmatch(r"[0-9]{4}", value)) and minimum <= int(value) <= maximum


def valid_height(value: str) -> bool:
    match = re.fullmatch(r"([0-9]+)(cm|in)", value)
    if match is None:
        return False

    height = int(match[1])
    return 150 <= height <= 193 if match[2] == "cm" else 59 <= height <= 76


def valid_passport(passport: dict[str, str]) -> bool:
    return (
        passport.keys() >= REQUIRED_FIELDS
        and valid_year(passport["byr"], 1920, 2002)
        and valid_year(passport["iyr"], 2010, 2020)
        and valid_year(passport["eyr"], 2020, 2030)
        and valid_height(passport["hgt"])
        and bool(re.fullmatch(r"#[0-9a-f]{6}", passport["hcl"]))
        and passport["ecl"] in {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}
        and bool(re.fullmatch(r"[0-9]{9}", passport["pid"]))
    )


def part2(data: str) -> int:
    return sum(valid_passport(passport) for passport in parse_passports(data))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

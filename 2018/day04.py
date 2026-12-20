from collections import Counter, defaultdict
from pathlib import Path


def sleep_records(records: list[str]) -> dict[int, Counter[int]]:
    sleep: dict[int, Counter[int]] = defaultdict(Counter)
    guard: int | None = None
    asleep: int | None = None

    for record in sorted(records):
        timestamp, event = record.split("] ", 1)
        minute = int(timestamp[-2:])

        match event.split():
            case ["Guard", guard_id, "begins", "shift"]:
                guard = int(guard_id[1:])

            case ["falls", "asleep"]:
                asleep = minute

            case ["wakes", "up"]:
                if guard is None or asleep is None:
                    raise ValueError("Invalid sleep record")

                sleep[guard].update(range(asleep, minute))
                asleep = None

            case _:
                raise ValueError(f"Unknown event: {event}")

    return sleep


def solve(data: str) -> tuple[int, int]:
    records = data.splitlines()

    sleep = sleep_records(records)

    guard1 = max(sleep, key=lambda g: sum(sleep[g].values()))

    minute1, _ = sleep[guard1].most_common(1)[0]

    answer1 = guard1 * minute1

    guard2 = max(sleep, key=lambda g: max(sleep[g].values()))

    minute2, _ = sleep[guard2].most_common(1)[0]

    return answer1, guard2 * minute2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")

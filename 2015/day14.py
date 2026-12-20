from collections import Counter
from dataclasses import dataclass
from pathlib import Path

DURATION = 2503


@dataclass(frozen=True)
class Reindeer:
    name: str
    speed: int
    fly_time: int
    rest_time: int

    def distance_at(self, seconds: int) -> int:
        cycles, remaining = divmod(
            seconds, self.fly_time + self.rest_time
        )

        flying = cycles * self.fly_time
        flying += min(remaining, self.fly_time)

        return flying * self.speed


reindeer: list[Reindeer] = []

for line in Path("day14.txt").read_text().splitlines():
    parts = line.split()

    reindeer.append(Reindeer(
        name=parts[0],
        speed=int(parts[3]),
        fly_time=int(parts[6]),
        rest_time=int(parts[13]),
    ))

def race_scores(
    reindeer: list[Reindeer],
    duration: int,
) -> Counter[str]:
    scores: Counter[str] = Counter()

    for second in range(1, duration + 1):
        distances = {
            r.name: r.distance_at(second)
            for r in reindeer
        }

        lead = max(distances.values())

        scores.update(
            name
            for name, distance in distances.items()
            if distance == lead
        )

    return scores

# Part 1
print(max(r.distance_at(DURATION) for r in reindeer))

# Part 2
print(max(race_scores(reindeer, DURATION).values()))

from pathlib import Path

instructions = Path("day01.txt").read_text().strip()

# Part 1
print(instructions.count("(") - instructions.count(")"))

# Part 2
floor = 0

for position, instruction in enumerate(instructions, start=1):
    floor += 1 if instruction == "(" else -1

    if floor == -1:
        print(position)
        break

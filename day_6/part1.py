import re
from functools import reduce

with open("./day_6/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

compactions = []
for i, line in enumerate(lines):
    parts = re.split(pattern=r"\s+", string=line)

    if parts[0] == "":
        parts.pop(0)

    if parts[-1] == "":
        parts.pop()

    if i == 0:
        compactions = [["", []] for j in range(len(parts))]

    if i == len(lines) - 1:
        for j in range(len(parts)):
            compactions[j][0] = parts[j]
    else:
        for j in range(len(parts)):
            compactions[j][1].append(int(parts[j]))

total = 0
for operation, nums in compactions:
    if operation == "+":
        total += reduce(lambda a, b: a + b, nums, 0)
    else:
        total += reduce(lambda a, b: a * b, nums, 1)

print(total)

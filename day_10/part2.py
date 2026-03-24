import re
import sys
from ortools.linear_solver import pywraplp

with open("./day_10/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

joltages_and_buttons = []

for line in lines:
    line_parts = re.match(r"\[(.*)\] (\((.*)\) )+(\{.*\})", line)

    buttons = []
    buttons_strings = re.findall(r"(\(([0-9],)*[0-9]\))", line_parts.group(2))
    for button_string, _ in buttons_strings:
        nums = set(map(int, button_string[1 : len(button_string) - 1].split(",")))
        buttons.append(nums)

    joltage_string = line_parts.group(len(line_parts.groups()))
    joltages_string = joltage_string[1 : len(joltage_string) - 1].split(",")
    joltages = []

    for joltage in joltages_string:
        joltages.append(int(joltage))

    joltages_and_buttons.append((joltages, buttons))


def get_max_size_jolt(joltage):
    max_size = -1
    for jolt in joltage:
        max_size = max(max_size, jolt)

    return max_size


solver = pywraplp.Solver.CreateSolver("SAT")
press_total = 0
for joltage, buttons in joltages_and_buttons:
    constraints = []
    for i in range(len(joltage)):
        answer = joltage[i]

        vars = []
        for index, button in enumerate(buttons):
            if i in button:
                vars.append(index)

        constraints.append((vars, answer))

    equation_vars = [
        solver.IntVar(0, get_max_size_jolt(joltage), f"x{i}")
        for i in range(len(buttons))
    ]

    for var_indexes, total in constraints:
        equation_part = 0
        for var_index in var_indexes:
            equation_part += equation_vars[var_index]
        
        solver.Add(equation_part == total)
    
    solver.Minimize(sum(equation_vars))
    status = solver.Solve()

    presses = int(solver.Objective().Value())
    press_total += presses
    print(f"Minimum number of presses for joltage {joltage} is {presses}")

print(press_total)

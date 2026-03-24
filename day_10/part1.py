import re
import sys

with open("./day_10/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

machines = []
for line in lines:
    line_parts = re.match(r"\[(.*)\] (\((.*)\) )+(\{.*\})", line)

    outcome = []
    for char in line_parts.group(1):
        outcome.append(char)

    buttons = []
    buttons_strings = re.findall(r"(\(([0-9],)*[0-9]\))", line_parts.group(2))
    for button_string, _ in buttons_strings:
        nums = list(map(int, button_string[1 : len(button_string) - 1].split(",")))
        buttons.append(nums)

    machines.append((outcome, buttons))


def apply_button_to_state(state, button):
    new_list = []
    for i, light in enumerate(state):
        if i in button:
            if light == "#":
                new_list.append(".")
            else:
                new_list.append("#")
        else:
            new_list.append(light)

    return new_list


def find_shortest_presses(outcome, state, buttons, press_count, limit):
    global visited
    min_button_presses = sys.maxsize

    if press_count > limit:
        return min_button_presses

    if state == outcome:
        return press_count

    button_index = 0
    while button_index < len(buttons):
        button = buttons[button_index]
        new_state = apply_button_to_state(state=state, button=button)
        min_button_presses = min(
            min_button_presses,
            find_shortest_presses(
                outcome=outcome,
                state=new_state,
                buttons=buttons,
                press_count=press_count + 1,
                limit=limit,
            ),
        )

        button_index += 1

    return min_button_presses


total = 0
visited = set()
for outcome, buttons in machines:
    depth_limit = 1
    fewest_presses = sys.maxsize

    while fewest_presses == sys.maxsize:
        fewest_presses = find_shortest_presses(
            outcome=outcome,
            state=["." for _ in range(len(outcome))],
            buttons=buttons,
            press_count=0,
            limit=depth_limit,
        )

        visited.clear()
        if fewest_presses == sys.maxsize:
            depth_limit += 1

    print(f"Presses for {outcome} is {fewest_presses}")
    total += fewest_presses

print(total)

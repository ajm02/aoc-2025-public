with open("./day_11/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

reactor_graph = {}
for line in lines:
    line_parts = line.split(" ")
    node = line_parts[0][: len(line_parts[0]) - 1]

    connections = []
    for part in line_parts[1:]:
        connections.append(part)

    reactor_graph[node] = connections

reactor_graph["out"] = ["out"]
current_states = ["you"]

while not all([True if node == "out" else False for node in current_states]):
    next_states = []

    while len(current_states) > 0:
        current_state = current_states.pop(0)
        for next_state in reactor_graph[current_state]:
            next_states.append(next_state)

    current_states = next_states

paths = len(current_states)
print(paths)
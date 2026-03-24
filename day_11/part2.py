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

def compute_possible_paths(start_node, destination_node):
    current_states_paths = {start_node: 1}
    paths = 0

    while len(current_states_paths.keys()) > 0:
        current_states = [(key, value) for key, value in current_states_paths.items()]
        next_current_states = {}

        for current_state, count in current_states:
            for next_state in reactor_graph[current_state]:
                next_current_states[next_state] = (
                    next_current_states.get(next_state, 0) + count
                )

        paths += next_current_states.get(destination_node, 0)

        if "out" in next_current_states.keys():
            del next_current_states["out"]

        current_states_paths = next_current_states

    return paths


answer = (
    compute_possible_paths("svr", "fft")
    * compute_possible_paths("fft", "dac")
    * compute_possible_paths("dac", "out")
)

print(answer)
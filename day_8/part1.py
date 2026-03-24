from math import sqrt
from collections import defaultdict

with open("./day_8/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

# Minimum edges to connect
EDGES_CONNECT = 1000

junction_boxes = []
for line in lines:
    vals = line.split(",")
    junction_boxes.append((int(vals[0]), int(vals[1]), int(vals[2])))

box_edges = []
for i, box in enumerate(junction_boxes):
    for j, other_box in enumerate(junction_boxes):
        if j <= i:
            continue

        x_dif = box[0] - other_box[0]
        y_dif = box[1] - other_box[1]
        z_dif = box[2] - other_box[2]
        distance = sqrt(x_dif * x_dif + y_dif * y_dif + z_dif * z_dif)
        box_edges.append({"box1": box, "box2": other_box, "distance": distance})

box_edges.sort(key=lambda node: node["distance"])
relevant_box_edges = box_edges[:EDGES_CONNECT]

box_graph = defaultdict(list)
for edge in relevant_box_edges:
    vertex1, vertex2, weight = edge["box1"], edge["box2"], edge["distance"]
    box_graph[vertex1].append(vertex2)
    box_graph[vertex2].append(vertex1)


junction_sizes = []
while len(box_graph.keys()) > 0:
    vertices = [next(iter(box_graph.keys()))]
    visited = set()
    junction_count = 1
    while len(vertices) > 0:
        to_explore = vertices.pop(0)
        for key in box_graph[to_explore]:
            if key not in visited:
                vertices.append(key)
        
        del box_graph[to_explore]
        visited.add(to_explore)
    
    junction_sizes.append(len(visited))

junction_sizes.sort(reverse=True)
answer = junction_sizes[0] * junction_sizes[1] * junction_sizes[2]
print(answer)

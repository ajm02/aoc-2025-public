from math import sqrt
from collections import defaultdict
import sys

with open("./day_8/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

junction_boxes = []
for line in lines:
    vals = line.split(",")
    junction_boxes.append((int(vals[0]), int(vals[1]), int(vals[2])))

box_edges = []
min_connection_distances = {}
for i, box in enumerate(junction_boxes):
    for j, other_box in enumerate(junction_boxes):
        if i == j:
            continue

        x_dif = box[0] - other_box[0]
        y_dif = box[1] - other_box[1]
        z_dif = box[2] - other_box[2]
        distance = sqrt(x_dif * x_dif + y_dif * y_dif + z_dif * z_dif)

        current_min = min_connection_distances.get(box, (0, sys.maxsize))[1]
        if distance < current_min:
            min_connection_distances[box] = (other_box, distance)

max_box = None
max_other_box = None
max_distance = -1
for box in min_connection_distances.keys():
    if min_connection_distances[box][1] > max_distance:
        max_distance = min_connection_distances[box][1]

        max_box = box
        max_other_box = min_connection_distances[box][0]

answer = max_box[0] * max_other_box[0]
print(answer)

with open("./day_9/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

tiles = []
for line in lines:
    col, row = line.split(",")
    tiles.append((int(row), int(col)))

tiles.sort()
max_area = -1
for i, tile in enumerate(tiles):
    for j, other_tile in enumerate(tiles):
        if j > i:
            width = abs(other_tile[1] - tile[1]) + 1
            length = abs(other_tile[0] - tile[0]) + 1
            max_area = max(max_area, length * width)

print(max_area)
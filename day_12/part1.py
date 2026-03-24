with open("./day_12/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

line_index = 1
shape_sizes = []

while line_index < 30:
    first_count = len(list(filter(lambda char: char == '#', list(lines[line_index]))))
    second_count = len(list(filter(lambda char: char == '#', list(lines[line_index + 1]))))
    third_count = len(list(filter(lambda char: char == '#', list(lines[line_index + 2]))))

    shape_sizes.append(first_count + second_count + third_count)
    line_index += 5


possible_count = 0
line_index -= 1
while line_index < len(lines):
    line_parts = lines[line_index].split(" ")
    cols, rows = tuple(map(int, line_parts[0][: len(line_parts[0]) - 1].split("x")))
    grid_area = cols * rows
    shape_counts = list(map(int, line_parts[1:]))
    
    shapes_area = 0
    for i in range(len(shape_counts)):
        shapes_area += shape_counts[i] * shape_sizes[i]
    
    if shapes_area <= grid_area:
        possible_count += 1

    line_index += 1

print(possible_count)

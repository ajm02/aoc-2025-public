with open("./day_7/real_input.txt", "r", encoding="utf-8") as input_file:
    grid = list(map(list, input_file.read().splitlines()))

start_col = None
for i, col in enumerate(grid[0]):
    if col == "S":
        start_col = i

ray_counts = {(0, start_col): 1}
rays = {(0, start_col)}
while next(iter(rays))[0] < len(grid) - 1:
    new_rays = set()
    while len(rays) > 0:
        ray_row, ray_col = rays.pop()
        new_row, new_col = ray_row + 1, ray_col

        if grid[new_row][new_col] == "^":
            new_rays.add((new_row, new_col + 1))
            new_rays.add((new_row, new_col - 1))
            ray_counts[(new_row, new_col + 1)] = ray_counts[(new_row, new_col + 1)] = (
                ray_counts.get((new_row, new_col + 1), 0)
                + ray_counts.get((ray_row, ray_col))
            )

            ray_counts[((new_row, new_col - 1))] = ray_counts.get(
                (new_row, new_col - 1), 0
            ) + ray_counts.get((ray_row, ray_col))
        else:
            new_rays.add((new_row, new_col))
            ray_counts[(new_row, new_col)] = ray_counts.get(
                (new_row, new_col), 0
            ) + ray_counts.get((ray_row, ray_col))

    rays = new_rays

possibilites = 0
for ray_index, count in ray_counts.items():
    if ray_index[0] == len(grid) - 1:
        possibilites += count

print(possibilites)

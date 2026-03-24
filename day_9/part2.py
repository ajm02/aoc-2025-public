from bisect import bisect_left

with open("./day_9/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

SIZE = 100000

class TreeList:

    def __init__(self):
        self.root = None
        self.left = None
        self.right = None

    def __repr__(self):
        return str(self.get_list())

    def add_value(self, value):
        if self.root == None:
            self.root = value
        else:
            if value < self.root:
                if self.left == None:
                    self.left = TreeList()

                self.left.add_value(value)
            else:
                if self.right == None:
                    self.right = TreeList()

                self.right.add_value(value)

    def get_list(self):
        if self.left == None and self.right == None:
            if self.root == None:
                return []
            else:
                return [self.root]
        elif self.left == None and self.right != None:
            return [self.root] + self.right.get_list()
        elif self.left != None and self.right == None:
            return self.left.get_list() + [self.root]
        else:
            return self.left.get_list() + [self.root] + self.right.get_list()


def build_polygon_struct(polygon):
    polygon_struct = [TreeList() for i in range(SIZE)]

    for point_row, point_col in polygon:
        polygon_struct[point_row].add_value(point_col)

    return polygon_struct


def build_polygon_struct_cols(polygon):
    polygon_struct = [TreeList() for i in range(SIZE)]

    for point_row, point_col in polygon:
        polygon_struct[point_col].add_value(point_row)

    return polygon_struct


def within_polygon(point, polygon):
    point_row, point_col = point
    polygon_struct = polygon
    as_list = polygon_struct[point_row].get_list()
    right_side_points = bisect_left(as_list, point_col)

    return len(as_list[right_side_points:]) % 2 == 1


def is_boundary_between(point1, point2, polygon_struct_hor, polygon_struct_vert):
    point1_row, point1_col = point1
    point2_row, point2_col = point2

    if point1_row == point2_row:
        intersections = polygon_struct_hor[point1_row].get_list()
        return bisect_left(intersections, point1_col) != bisect_left(
            intersections, point2_col
        )

    intersections = polygon_struct_vert[point1_col].get_list()
    return bisect_left(intersections, point1_row) != bisect_left(
        intersections, point2_row
    )


# Find the tiles
tiles = []
for line in lines:
    col, row = line.split(",")
    tiles.append((int(row), int(col)))

print("Found all tiles")

# Find the shape boundaries and get all inner points
boundaries = set()
horizontal_inner_points = []
vertical_inner_points = []
cur_tile_index = 0
while cur_tile_index < len(tiles):
    cur_tile = tiles[cur_tile_index]
    next_tile = tiles[(cur_tile_index + 1) % len(tiles)]

    if next_tile[0] != cur_tile[0]:
        if next_tile[0] > cur_tile[0]:
            for i in range(cur_tile[0], next_tile[0] + 1):
                if not (i == cur_tile[0] or i == next_tile[0]):
                    vertical_inner_points.append((i, cur_tile[1]))
                boundaries.add((i, cur_tile[1]))
        else:
            for i in range(next_tile[0], cur_tile[0] + 1):
                if not (i == next_tile[0] or i == cur_tile[0]):
                    vertical_inner_points.append((i, cur_tile[1]))
                boundaries.add((i, cur_tile[1]))
    else:
        if next_tile[1] > cur_tile[1]:
            for i in range(cur_tile[1], next_tile[1] + 1):
                if not (i == cur_tile[1] or i == next_tile[1]):
                    horizontal_inner_points.append((cur_tile[0], i))
                boundaries.add((cur_tile[0], i))
        else:
            for i in range(next_tile[1], cur_tile[1] + 1):
                if not (i == next_tile[1] or i == cur_tile[1]):
                    horizontal_inner_points.append((cur_tile[0], i))
                boundaries.add((cur_tile[0], i))

    cur_tile_index += 1

print("Found all boundaries")


# Add outer points from inner points
boundaries = build_polygon_struct(boundaries)
outer_shape_boundaries = set()
for point in vertical_inner_points:
    left_point, right_point = (point[0], point[1] - 1), (point[0], point[1] + 1)

    if within_polygon(left_point, boundaries):
        outer_shape_boundaries.add(right_point)
    else:
        outer_shape_boundaries.add(left_point)

for point in horizontal_inner_points:
    up_point, down_point = (point[0] - 1, point[1]), (point[0] + 1, point[1])

    if within_polygon(up_point, boundaries):
        outer_shape_boundaries.add(down_point)
    else:
        outer_shape_boundaries.add(up_point)

print("Found all outer points")


# Connect up all the edges
cur_tile_index = 0
while cur_tile_index < len(tiles):
    prev_tile = tiles[(cur_tile_index - 1) % len(tiles)]
    cur_tile = tiles[cur_tile_index]
    next_tile = tiles[(cur_tile_index + 1) % len(tiles)]

    if (prev_tile[0] > cur_tile[0] and next_tile[1] > cur_tile[1]) or (
        prev_tile[1] > cur_tile[1] and next_tile[0] > cur_tile[0]
    ):
        if not within_polygon((cur_tile[0] - 1, cur_tile[1] - 1), boundaries):
            base_point = (cur_tile[0] - 1, cur_tile[1] - 1)
        else:
            base_point = (cur_tile[0] + 1, cur_tile[1] + 1)

        outer_shape_boundaries.add(base_point)
        outer_shape_boundaries.add((base_point[0] + 1, base_point[1]))
        outer_shape_boundaries.add((base_point[0], base_point[1] + 1))

    elif (prev_tile[1] < cur_tile[1] and next_tile[0] > cur_tile[0]) or (
        prev_tile[0] > cur_tile[0] and next_tile[1] < cur_tile[1]
    ):
        if not within_polygon((cur_tile[0] - 1, cur_tile[1] + 1), boundaries):
            base_point = (cur_tile[0] - 1, cur_tile[1] + 1)
        else:
            base_point = (cur_tile[0] + 1, cur_tile[1] - 1)

        outer_shape_boundaries.add(base_point)
        outer_shape_boundaries.add((base_point[0], base_point[1] - 1))
        outer_shape_boundaries.add((base_point[0] + 1, base_point[1]))
    elif (prev_tile[0] < cur_tile[0] and next_tile[1] > cur_tile[1]) or (
        prev_tile[1] > cur_tile[1] and next_tile[0] < cur_tile[0]
    ):
        if not within_polygon((cur_tile[0] + 1, cur_tile[1] - 1), boundaries):
            base_point = (cur_tile[0] + 1, cur_tile[1] - 1)
        else:
            base_point = (cur_tile[0] - 1, cur_tile[1] + 1)

        outer_shape_boundaries.add(base_point)
        outer_shape_boundaries.add((base_point[0] - 1, base_point[1]))
        outer_shape_boundaries.add((base_point[0], base_point[1] + 1))
    else:
        if not within_polygon((cur_tile[0] + 1, cur_tile[1] + 1), boundaries):
            base_point = (cur_tile[0] + 1, cur_tile[1] + 1)
        else:
            base_point = (cur_tile[0] - 1, cur_tile[1] - 1)

        outer_shape_boundaries.add(base_point)
        outer_shape_boundaries.add((base_point[0] - 1, base_point[1]))
        outer_shape_boundaries.add((base_point[0], base_point[1] - 1))

    cur_tile_index += 1

print("Connected all outer edges")


outer_shape_boundaries_hor_struct = build_polygon_struct(outer_shape_boundaries)
outer_shape_boundaries_vert_struct = build_polygon_struct_cols(outer_shape_boundaries)
max_area = -1
for i, tile in enumerate(tiles):
    for j, other_tile in enumerate(tiles):
        if j > i:
            corners = [
                tile,
                (tile[0], other_tile[1]),
                (other_tile[0], tile[1]),
                other_tile,
            ]

            if not any(
                map(
                    lambda point: is_boundary_between(
                        point[0],
                        point[1],
                        outer_shape_boundaries_hor_struct,
                        outer_shape_boundaries_vert_struct,
                    ),
                    [
                        (corners[0], corners[1]),
                        (corners[0], corners[2]),
                        (corners[1], corners[3]),
                        (corners[2], corners[3]),
                    ],
                )
            ):
                width = abs(other_tile[1] - tile[1]) + 1
                length = abs(other_tile[0] - tile[0]) + 1
                max_area = max(max_area, length * width)

print(f"Maximum area that can be formed: {max_area}")

with open("./day_4/real_input.txt", "r", encoding="utf-8") as input_file:
    grid = list(map(list, input_file.read().splitlines()))


def index_exists(row, col):
    return row >= 0 and row < len(grid) and col >= 0 and col < len(grid[0])

removal_count = 0
to_remove = []

while True:
    for row, line in enumerate(grid):
        for col, spot in enumerate(line):
            if spot == '@':
                adjacent_count = 0

                for i in range(col - 1, col + 2):
                    if index_exists(row - 1, i):
                        if grid[row - 1][i] == '@':
                            adjacent_count += 1
                    
                    if index_exists(row + 1, i):
                        if grid[row + 1][i] == '@':
                            adjacent_count += 1
                
                if index_exists(row, col - 1):
                    if grid[row][col - 1] == '@':
                        adjacent_count += 1
                
                if index_exists(row, col + 1):
                    if grid[row][col + 1] == '@':
                        adjacent_count += 1
                
                if adjacent_count < 4:
                    to_remove.append((row, col))
    
    if not to_remove:
        break

    for row, col in to_remove:
        grid[row][col] = '.'

    removal_count += len(to_remove)
    to_remove.clear()

print(removal_count)
import re
from functools import reduce

with open("./day_6/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

split_points = []
cur_operations = []
for i in range(len(lines[-1])):
    if lines[-1][i] == '+' or lines[-1][i] == '*':
        cur_operations.append(lines[-1][i])
        split_points.append(i - 1)

# We don't need the first split point and need an imaginary last split point
split_points.pop(0)
split_points.append(len(lines[0]))

cur_split_point = 0
cur_operation = 0
cur_pos = 0
nums_set = []
total = 0
while cur_pos <= len(lines[0]):
    if split_points[cur_split_point] == cur_pos:
        if cur_operations[cur_operation] == '+':
            total += reduce(lambda a, b: a + b, nums_set, 0)
        else:
            total += reduce(lambda a, b: a * b, nums_set, 1)
        
        cur_operation += 1
        cur_split_point += 1
        nums_set.clear()
            
    else:
        consumed_str = ""
        for i in range(len(lines) - 1):
            if lines[i][cur_pos] != ' ':
                consumed_str += lines[i][cur_pos]
        
        nums_set.append(int(consumed_str))

    cur_pos += 1

print(total)
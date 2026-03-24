import sys

with open("./day_5/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()


line_index = 0
minimum = sys.maxsize
maximum = -1
ranges = []
while lines[line_index] != '':
    lower_range, upper_range = lines[line_index].split("-")
    ranges.append((int(lower_range), int(upper_range)))

    minimum = min(minimum, int(lower_range))
    maximum = max(maximum, int(upper_range))
    line_index += 1

spoiled = 0
cur_number = minimum
for lower_range, upper_range in ranges:
    if lower_range == cur_number:
        cur_number = upper_range

while cur_number != maximum:
    higher_move = -1
    for lower_range, upper_range in ranges:
        if lower_range <= cur_number:
            if upper_range > cur_number:
                higher_move = upper_range

    if higher_move != -1:
        cur_number = higher_move
        print(f"Current number has been updated to high range: {cur_number}")
    else:
        minimum_low_range = sys.maxsize
        for lower_range, upper_range in ranges:
            if lower_range > cur_number:
                minimum_low_range = min(minimum_low_range, lower_range)
        
        spoiled += minimum_low_range - cur_number - 1
        cur_number = minimum_low_range
        print(f"Current number has been updated to low range: {cur_number}")
        for lower_range, upper_range in ranges:
            if lower_range == cur_number:
                cur_number = upper_range
        
        print(f"Current number has been updated to high range: {cur_number}")

total = maximum - minimum + 1
fresh = total - spoiled
print(fresh)





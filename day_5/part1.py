with open("./day_5/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()


line_index = 0
ranges = []
nums = []
while lines[line_index] != '':
    lower_range, upper_range = lines[line_index].split("-")
    ranges.append((int(lower_range), int(upper_range)))
    line_index += 1

line_index += 1
while line_index < len(lines):
    nums.append(int(lines[line_index]))
    line_index += 1

fresh_count = 0
for num in nums:
    for lower_range, upper_range in ranges:
        if num >= lower_range and num <= upper_range:
            fresh_count += 1
            break

print(fresh_count)


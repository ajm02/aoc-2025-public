with open("./day_2/real_input.txt", "r", encoding="utf-8") as input_file:
    ranges = input_file.read()

invalid_count = 0
for the_range in ranges.split(","):
    lower_range, upper_range = map(int, the_range.split("-"))

    for i in range(lower_range, upper_range + 1):
        i_str = str(i)
        if len(i_str) % 2 == 0:
            if i_str[: int(len(i_str) / 2)] == i_str[int(len(i_str) / 2) :]:
                invalid_count += i
    
print(invalid_count)

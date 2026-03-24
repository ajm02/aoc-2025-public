with open("./day_3/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

total = 0
for line in lines:
    largest_string = line[len(line) - 12 :] 
    
    add_digit_index = len(line) - 13
    cur_max = int(largest_string)

    while add_digit_index >= 0:
        larger_nums = [cur_max]
        for i in range(12):
            new_large_string = line[add_digit_index] + largest_string[:i] + largest_string[i + 1:]
            if int(new_large_string) > cur_max:
                larger_nums.append(int(new_large_string))
        
        largest_of_them = -1
        for num in larger_nums:
            largest_of_them = max(largest_of_them, num)
        
        cur_max = largest_of_them
        largest_string = str(cur_max)
        add_digit_index -= 1
    
    total += cur_max

print(total)
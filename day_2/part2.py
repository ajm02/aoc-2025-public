with open("./day_2/real_input.txt", "r", encoding="utf-8") as input_file:
    ranges = input_file.read()

invalid_count = 0
for the_range in ranges.split(","):
    lower_range, upper_range = map(int, the_range.split("-"))

    for i in range(lower_range, upper_range + 1):
        i_str = str(i)
        valid = True
        
        for j in range(2, len(i_str) + 1):
            if len(i_str) % j == 0:
                chunk_size = int(len(i_str) / j)
                low_range = chunk_size
                up_range = chunk_size + chunk_size
                search_chunk = i_str[0 : chunk_size]

                repeating = True
                while low_range < len(i_str):
                    if i_str[low_range : up_range] != search_chunk:
                        repeating = False
                        break
                    
                    low_range = up_range
                    up_range += chunk_size
                
                if repeating:
                    valid = False
                    break
        
        if not valid:
            invalid_count += i
    
print(invalid_count)
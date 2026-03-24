with open("./day_3/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

total = 0
for line in lines:
    bank_max = -1
    for i, digit_word in enumerate(line):
        for j, other_digit_word in enumerate(line):
            if j > i:
                bank_max = max(bank_max, int(digit_word + other_digit_word))
    
    total += bank_max

print(total)



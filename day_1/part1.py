with open("./day_1/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

pos = 50
password = 0
for rotation in lines:
    dir = rotation[0]
    number = int(rotation[1:])

    if dir == 'L':
        pos = (pos - number) % 100
    else:
        pos = (pos + number) % 100
    
    if pos == 0:
        password += 1
    
print(password)





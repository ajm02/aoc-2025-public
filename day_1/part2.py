with open("./day_1/real_input.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

pos = 50
password = 0
for rotation in lines:
    dir = rotation[0]
    number = int(rotation[1:])

    while number >= 100:
        number -= 100
        password += 1

    if dir == "L":
        if pos - number <= 0 and pos != 0:
            password += 1
        pos = (pos - number) % 100
    else:
        if pos + number >= 100 and pos != 0:
            password += 1
        pos = (pos + number) % 100

print(password)

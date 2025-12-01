import os

current_dir = os.getcwd()
START = 50


def rotate(current, rotation):
    num = int(rotation[1:])
    result = 0
    if rotation[0] == "L":
        result = (100 + current - num) % 100
    elif rotation[0] == "R":
        result = (100 + current + num) % 100
    return result


def zeros_reach(current, rotation):
    num = int(rotation[1:])
    count = 0
    cycle = num // 100
    if rotation[0] == "L":
        num %= 100
        if current == 0:
            current += 100

        current -= num
        if current < 0:
            count += 1
    elif rotation[0] == "R":
        num %= 100
        current += num
        if current > 100:
            count += 1
    return count + cycle


with open("input.txt", "r") as file:
    content = file.read()
    content = content.splitlines()

    current = START
    count = 0
    counted_reach = 0
    for rotation in content:
        rotated = rotate(current, rotation)
        if rotated == 0:
            count += 1
        counted_reach += zeros_reach(current, rotation)
        print(rotation, count, counted_reach)
        current = rotated

    print("password", count + counted_reach)

file = open("input.txt").read().splitlines()

def number_of_press(target, actual, buttons, pressed = 0, index=0):
    if(actual == target):
        return pressed

    if(index == len(buttons)):
        return -1

    without_press = number_of_press(target, list(actual), buttons, pressed, index + 1)
    for button in buttons[index]:
        actual[button] = not actual[button]

    with_press = number_of_press(target, list(actual), buttons, pressed + 1, index + 1)

    if(with_press != -1 and without_press != -1):
        return min(with_press, without_press)
    elif(without_press != -1):
        return without_press
    elif with_press != -1:
        return with_press
    return -1


part1 = 0
i = 0
for line in file:
    i += 1
    print(i)
    line = line.split()

    target = [True if char == '#' else False for char in line[0][1:-1]]
    actual = [False for _ in range(len(target))]

    buttons = [[int(index) for index in list[1:-1].split(",")] for list in line[1:-1]]

    pressed = number_of_press(target, actual, buttons)
    part1 += pressed

print(part1)
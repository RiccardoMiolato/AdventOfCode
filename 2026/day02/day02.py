from sympy import sequence


file = open("input.txt")

COLOR_POSITIONS = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

counter =  {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0,
}

def distance(actual_pos, next_pos):
    if(next_pos <= actual_pos):
        return next_pos + 6 - actual_pos
    else:
        return next_pos - actual_pos

program_sequence = [c for c in file.readline().strip()]

actual_pos = 0
steps = 0
steps2 = 0

for next in program_sequence:
    # For part 2
    counter[next] += 1

    steps += distance(actual_pos, COLOR_POSITIONS[next])
    actual_pos = COLOR_POSITIONS[next]

sequence = ['r', 'v', 'b', 'g', 'y', 'o']
actual_pos = 0
for color in sequence:
    while counter[color] > 0:
        counter[color] -= 1
        steps2 += distance(actual_pos, COLOR_POSITIONS[color])
        actual_pos = COLOR_POSITIONS[color]

print("Part 1: ", steps)
print("Part 2: ", steps2)

file = open("input.txt")

points = {}

lines = file.readlines()

rows = len(lines)
cols = len(lines[0].strip())

def is_valid_point(i, j):
    return i >= 0 and i < rows and j >= 0 and j < cols and lines[i][j] == '#'

for i, line in enumerate(lines):
    for j, char in enumerate(line.strip()):
        if char == '#':
            if points.get(i) is None:
                points[i] = set()
                points[i].add(j)
            else:
                points[i].add(j)

n_squares = 0
n_rotated_squares = 0
for i1 in points:
    for i2 in range(i1 + 1, rows):
        if(points.get(i2) is None):
            continue

        edge_len = i2 - i1

        for j1 in points[i1]:
            for j2 in points[i2]:
                if(j1 < j2 and j2 - j1 == edge_len):
                    if(is_valid_point(i1, j2) and is_valid_point(i2, j1)):
                        n_squares += 1
                elif(j1 > j2):
                    if(is_valid_point(i1 + j1 - j2, j1 + i2 - i1) and is_valid_point(i2 + j1 - j2, j2 + i2 - i1)):
                        n_rotated_squares += 1

print("Part 1: ", n_squares)
print("Part 2: ", n_squares +n_rotated_squares)
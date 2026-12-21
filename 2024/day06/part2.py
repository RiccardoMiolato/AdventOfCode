def move_up(obstacles, i, j):
    while i - 1 >= 0:
        if lines[i - 1][j] == '#':
            visited[i][j] = 3
            return move_right(obstacles, i, j)

        if visited[i][j] == 0:
            visited[i][j] = 1
        else:
            obstacles += 1
        i -= 1

    return obstacles

def move_down(obstacles, i, j):
    while i + 1 < rows:
        if lines[i + 1][j] == '#':
            visited[i][j] = 3
            return move_left(obstacles, i, j)

        if visited[i][j] == 0:
            visited[i][j] = 1
        else:
            obstacles += 1
        i += 1

    return obstacles

def move_right(obstacles, i, j):
    while j + 1 < cols:
        if lines[i][j + 1] == '#':
            visited[i][j] = 3
            return move_down(obstacles, i, j)

        if visited[i][j] == 0:
            visited[i][j] = 2
        elif visited[i][j] == 1:
            obstacles += 1
        j += 1

    return obstacles

def move_left(obstacles, i, j):
    while j - 1 >= 0:
        if lines[i][j - 1] == '#':
            visited[i][j] = 3
            return move_up(obstacles, i, j)

        if visited[i][j] == 0:
            visited[i][j] = 2
        elif visited[i][j] == 1:
            obstacles += 1
        j -= 1

    return obstacles

file = open("input.txt")
lines = [line.rstrip('\n') for line in file.readlines()]

guard_position = (0, 0)
rows = len(lines)
cols = len(lines[0])

visited = [[0 for _ in range(0, cols)] for _ in range(0, rows)]

for (i, line) in enumerate(lines):
    line = [el for el in line]
    if '^' in line:
        guard_position = (i, line.index('^'))

sum = move_up(0, guard_position[0], guard_position[1])

print(sum + 1)
def move_up(tot_steps, i, j):
    while i - 1 >= 0:
        if lines[i - 1][j] == '#':
            return move_right(tot_steps, i, j)

        if not visited[i][j]:
            visited[i][j] = True
            tot_steps += 1
        i -= 1

    return tot_steps

def move_down(tot_steps, i, j):
    while i + 1 < rows:
        if lines[i + 1][j] == '#':
            return move_left(tot_steps, i, j)

        if not visited[i][j]:
            visited[i][j] = True
            tot_steps += 1
        i += 1

    return tot_steps

def move_right(tot_steps, i, j):
    while j + 1 < cols:
        if lines[i][j + 1] == '#':
            return move_down(tot_steps, i, j)

        if not visited[i][j]:
            visited[i][j] = True
            tot_steps += 1
        j += 1

    return tot_steps

def move_left(tot_steps, i, j):
    while j - 1 >= 0:
        if lines[i][j - 1] == '#':
            return move_up(tot_steps, i, j)

        if not visited[i][j]:
            visited[i][j] = True
            tot_steps += 1
        j -= 1

    return tot_steps

file = open("input.txt")
lines = [line.rstrip('\n') for line in file.readlines()]

guard_position = (0, 0)
rows = len(lines)
cols = len(lines[0])

visited = [[False for _ in range(0, cols)] for _ in range(0, rows)]

for (i, line) in enumerate(lines):
    line = [el for el in line]
    if '^' in line:
        guard_position = (i, line.index('^'))

sum = move_up(0, guard_position[0], guard_position[1])

print(sum + 1)
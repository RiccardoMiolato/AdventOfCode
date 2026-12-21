def find_region(i, j, region_char, area = 0, perimeter = 0):
    if i < 0 or i >= rows:
        return (area, perimeter + 1)
    elif j < 0 or j >= cols:
        return (area, perimeter + 1)
    else:
        if lines[i][j] != region_char:
            return (area, perimeter + 1)
        elif not visited[i][j]:
            visited[i][j] = True
            up = find_region(i - 1, j, region_char, area, perimeter)
            down = find_region(i + 1, j, region_char, area, perimeter)
            left = find_region(i, j - 1, region_char, area, perimeter)
            right = find_region(i, j + 1, region_char, area, perimeter)
            return (up[0] + down[0] + left[0] + right[0] + 1, up[1] + down[1] + left[1] + right[1])
        else:
            return (area, perimeter)

file = open("input.txt")
lines = [[el for el in line.rstrip("\n")] for line in file.readlines()]

rows = len(lines)
cols = len(lines[0])

visited = [[False for _ in range(cols)] for _ in range(rows)]

sum = 0

for i in range(rows):
    for j in range(cols):
        if not visited[i][j]:
            result = find_region(i, j, lines[i][j])
            sum += result[0] * result[1]

print(sum)
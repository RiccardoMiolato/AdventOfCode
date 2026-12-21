file = open("input.txt")
line = file.readlines()[0].rstrip('\n')

disk_map = []
index = 0

for (i, el) in enumerate(line):
    if i % 2 == 0:
        for _ in range(int(el)):
            disk_map.append(str(index))
        index += 1
    else:
        for _ in range(int(el)):
            disk_map.append('.')

end = len(disk_map) - 1
start = 0

while start < end:
    if disk_map[end] == '.':
        end -= 1
    elif disk_map[start] != '.':
        start += 1
    else:
        tmp = disk_map[end]
        disk_map[end] = disk_map[start]
        disk_map[start] = tmp
        start += 1
        end -= 1

sum = 0

for (i, el) in enumerate(disk_map):
    if el == '.':
        break
    else:
        sum += i * int(el)

print(sum)
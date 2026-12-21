file = open("input.txt")
line = file.readlines()[0].rstrip('\n')

disk_map = []
index = 0

for (i, el) in enumerate(line):
    if i % 2 == 0:
        disk_map.append((0, int(el), str(index)))
        index += 1
    else:
        disk_map.append((1, int(el), '.'))

end = len(disk_map) - 1

while end >= 0:
    if disk_map[end][0] == 0:
        start = 0

        while start < end:
            if disk_map[start][0] == 1:
                if disk_map[start][1] == disk_map[end][1]:
                    tmp = disk_map[start]
                    disk_map[start] = disk_map[end]
                    disk_map[end] = tmp

                    if disk_map[end - 1][0] == 1:
                        disk_map[end - 1] = (1, len(disk_map[end - 1]) + len(disk_map[end]), '.')
                        disk_map.pop(end)

                    if end < len(disk_map) and disk_map[end][0] == 1:
                        disk_map[end - 1] = (1, len(disk_map[end - 1]) + len(disk_map[end]), '.')
                        disk_map.pop(end)

                    break
                elif disk_map[start][1] > disk_map[end][1]:
                    disk_map.insert(start, disk_map[end])
                    start += 1
                    end += 1
                    disk_map[end] = (1, len(disk_map[end]), '.')
                    disk_map[start] = (1, len(disk_map[start]) - len(disk_map[end]), '.')

                    if disk_map[end - 1][0] == 1:
                        disk_map[end - 1] = (1, len(disk_map[end - 1]) + len(disk_map[end]), '.')
                        disk_map.pop(end)

                    if end < len(disk_map) and disk_map[end][0] == 1:
                        disk_map[end - 1] = (1, len(disk_map[end - 1]) + len(disk_map[end]), '.')
                        disk_map.pop(end)

                    break

            start += 1

    end -= 1

for el in disk_map:
    print(el)
    print(el[2] * el[1])

string = ''.join([el[2] * el[1] for el in disk_map])
print(string)

# sum = 0

# for (i, el) in enumerate(disk_map):
#     if el != '.':
#         sum += i * int(el)

# print(sum)
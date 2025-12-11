file = open("input.txt").read().splitlines()

graph = {}
visited = {}
paths = {}
paths_conditioned = {}

for line in file:
    parts = line.split(": ")
    device = parts[0]
    outputs = parts[1].split()

    if(device not in graph):
        graph[device] = outputs
        visited[device] = False
        paths[device] = 0
        paths_conditioned[device] = 0

def dfs(node):
    if(node == "out"):
        return 1

    if(visited[node]):
        return paths[node]

    visited[node] = True

    for neighbour in graph[node]:
        paths[node] += dfs(neighbour)

    return paths[node]

def dfs_conditioned(node, fft=False, dac=False, memo=None):
    if memo is None:
        memo = {}

    if node == "out":
        if fft and dac:
            return (1, 1)
        else:
            return (1, 0)

    if node == "fft":
        fft = True
    if node == "dac":
        dac = True

    state = (node, fft, dac)

    if state in memo:
        return memo[state]

    memo[state] = (0, 0)

    total = 0
    conditioned = 0

    for neighbour in graph[node]:
        (a, b) = dfs_conditioned(neighbour, fft, dac, memo)
        total += a
        conditioned += b

    memo[state] = (total, conditioned)
    return (total, conditioned)

part1 = dfs("you")

for device in graph:
    visited[device] = False
    paths[device] = 0

part2 = dfs_conditioned("svr", False, False)

print(part1)
print(part2)
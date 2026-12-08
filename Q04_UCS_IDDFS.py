import heapq
graph = {"S": {"A": 2, "B": 5}, "A": {"B": 1, "G": 6}, "B": {"G": 2}, "G": {}}

def ucs(start, goal):
    queue = [(0, [start])]
    visited = set()
    while queue:
        cost, path = heapq.heappop(queue)
        node = path[-1]
        if node in visited:
            continue
        visited.add(node)
        if node == goal:
            return path, cost
        for neighbor, weight in graph[node].items():
            heapq.heappush(queue, (cost + weight, path + [neighbor]))

def limited(path, goal, remaining):
    node = path[-1]
    if node == goal:
        return path
    if remaining > 0:
        for neighbor in graph[node]:
            if neighbor not in path:
                answer = limited(path + [neighbor], goal, remaining - 1)
                if answer:
                    return answer

def iddfs(start, goal):
    for limit in range(len(graph)):
        path = limited([start], goal, limit)
        if path:
            return path, len(path) - 1

print("UCS (path, total cost):", ucs("S", "G"))
print("IDDFS (path, edge count):", iddfs("S", "G"))

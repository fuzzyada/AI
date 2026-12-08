import heapq
graph = {"S": {"A": 2, "B": 5}, "A": {"B": 1, "G": 6}, "B": {"G": 2}, "G": {}}
h = {"S": 4, "A": 3, "B": 2, "G": 0}
infinity = float("inf")

def children(path, cost):
    result = []
    for node, weight in graph[path[-1]].items():
        if node not in path:
            new_cost = cost + weight
            result.append((new_cost + h[node], new_cost, path + [node]))
    return result

def astar(start, goal):
    queue = [(h[start], 0, [start])]
    while queue:
        estimate, cost, path = heapq.heappop(queue)
        if path[-1] == goal:
            return path, cost
        for child in children(path, cost):
            heapq.heappush(queue, child)

def bounded(path, cost, goal, limit):
    estimate = cost + h[path[-1]]
    if estimate > limit:
        return None, estimate
    if path[-1] == goal:
        return path, cost
    next_limit = infinity
    for _, new_cost, route in children(path, cost):
        answer, value = bounded(route, new_cost, goal, limit)
        if answer:
            return answer, value
        next_limit = min(next_limit, value)
    return None, next_limit

def ida(start, goal):
    limit = h[start]
    while limit < infinity:
        path, value = bounded([start], 0, goal, limit)
        if path:
            return path, value
        limit = value

def rbfs(path, cost, estimate, goal, limit):
    if path[-1] == goal:
        return path, cost
    options = []
    for value, new_cost, route in children(path, cost):
        options.append((max(value, estimate), new_cost, route))
    while options:
        options.sort()
        best, new_cost, route = options[0]
        if best > limit or best == infinity:
            return None, best
        alternative = infinity
        if len(options) > 1:
            alternative = options[1][0]
        answer, value = rbfs(route, new_cost, best, goal, min(limit, alternative))
        if answer:
            return answer, value
        options[0] = (value, new_cost, route)
    return None, infinity

print("A*:", astar("S", "G"))
print("IDA*:", ida("S", "G"))
print("RBFS:", rbfs(["S"], 0, h["S"], "G", infinity))

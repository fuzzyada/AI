graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}

def dfs(node, visited):
    visited.append(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)

def bfs(start):
    queue = [start]
    visited = [start]
    for node in queue:
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)
    return visited

order = []
dfs("A", order)
print("DFS:", order)
print("BFS:", bfs("A"))

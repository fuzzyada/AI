size = 4
start = (0, 0)
gold = (2, 2)
wumpus = (3, 0)
pits = {(0, 3), (3, 3)}

def neighbors(cell):
    row, col = cell
    result = []
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        r, c = row + dr, col + dc
        if 0 <= r < size and 0 <= c < size:
            result.append((r, c))
    return result

def explore(cell):
    visited.add(cell)
    path.append(cell)
    if cell == gold:
        return True
    nearby = neighbors(cell)
    breeze = any(square in pits for square in nearby)
    stench = wumpus in nearby
    if not breeze and not stench:
        safe.update(nearby)
    for square in nearby:
        if square in safe and square not in visited:
            if explore(square):
                return True
            path.append(cell)
    return False

visited = set()
safe = {start}
path = []
found = explore(start)
print("Agent path:", path)
if found:
    print("Gold found safely at", gold)
else:
    print("Stopped safely without finding gold.")

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
start = (1, 2, 3, 5, 0, 6, 4, 7, 8)

def neighbors(board):
    blank = board.index(0)
    row, col = divmod(blank, 3)
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            other = 3 * r + c
            tiles = list(board)
            tiles[blank], tiles[other] = tiles[other], tiles[blank]
            result.append(tuple(tiles))
    return result

def show(board):
    for i in range(0, 9, 3):
        print(*board[i:i + 3])

def manhattan(board):
    total = 0
    for i, tile in enumerate(board):
        if tile != 0:
            r, c = divmod(i, 3)
            gr, gc = divmod(goal.index(tile), 3)
            total += abs(r - gr) + abs(c - gc)
    return total

def beam_search(width):
    beam = [[start]]
    seen = {start}
    iterations = 0
    while beam:
        candidates = {}
        for path in beam:
            if path[-1] == goal:
                return path, iterations
            for board in neighbors(path[-1]):
                if board not in seen and board not in candidates:
                    candidates[board] = path + [board]
        ranked = sorted(candidates, key=manhattan)
        beam = []
        for board in ranked[:width]:
            beam.append(candidates[board])
            seen.add(board)
        iterations += 1
    return None, iterations

print("Initial state:")
show(start)
print("Goal state:")
show(goal)
path, iterations = beam_search(3)
print("Iterations:", iterations)
if path:
    for step, board in enumerate(path):
        print("Step", step)
        show(board)
else:
    print("Search failed at this beam width.")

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

def solvable(board):
    inversions = 0
    for i in range(9):
        for j in range(i + 1, 9):
            if board[i] and board[j] and board[i] > board[j]:
                inversions += 1
    return inversions % 2 == 0

def minimax(path, remaining, maximizing):
    board = path[-1]
    if board == goal:
        return 1, path
    if remaining == 0:
        return 0, None
    if not maximizing:
        return minimax(path, remaining, True)
    for child in neighbors(board):
        if child not in path:
            score, answer = minimax(path + [child], remaining - 1, False)
            if score == 1:
                return score, answer
    return 0, None

if solvable(start):
    limit = 0
    while True:
        score, path = minimax([start], limit, True)
        if score == 1:
            break
        limit += 1
    print("Minimum number of slides:", limit)
    for step, board in enumerate(path):
        print("Step", step)
        show(board)
else:
    print("This puzzle is unsolvable.")

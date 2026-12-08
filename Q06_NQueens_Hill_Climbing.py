import random
def conflicts(board):
    count = 0
    for a in range(len(board)):
        for b in range(a + 1, len(board)):
            if board[a] == board[b] or abs(board[a] - board[b]) == b - a:
                count += 1
    return count

def random_board(n):
    board = []
    for column in range(n):
        board.append(random.randrange(n))
    return board

def climb(board, mode):
    for step in range(201):
        current = conflicts(board)
        if current == 0 or step == 200:
            return board, step
        moves = []
        improving = []
        best = board
        best_score = current
        for col in range(len(board)):
            for row in range(len(board)):
                if row == board[col]:
                    continue
                trial = board.copy()
                trial[col] = row
                score = conflicts(trial)
                moves.append(trial)
                if score < current:
                    improving.append(trial)
                if score < best_score:
                    best, best_score = trial, score
        if mode == "Random walk" and (not improving or random.random() < 0.2):
            board = random.choice(moves)
        elif mode == "Stochastic" and improving:
            board = random.choice(improving)
        elif best_score < current:
            board = best
        else:
            return board, step

random.seed(7)
n = 8
start = random_board(n)
print("Starting rows by column:", start)
for mode in ["Hill climbing", "Stochastic", "Random walk", "Random restart"]:
    attempts = 100 if mode == "Random restart" else 1
    board = start
    for attempt in range(1, attempts + 1):
        if attempt > 1:
            board = random_board(n)
        board, steps = climb(board, mode)
        if conflicts(board) == 0:
            break
    print(mode, "board:", board, "attacks:", conflicts(board), "attempts:", attempt)

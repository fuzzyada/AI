lines = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def outcome(board):
    for a, b, c in lines:
        if board[a] == board[b] == board[c] != " ":
            if board[a] == "O":
                return 1
            return -1
    if " " not in board:
        return 0
    return None

def minimax(board, player, alpha, beta):
    result = outcome(board)
    if result is not None:
        return result
    best = -2 if player == "O" else 2
    for square in range(9):
        if board[square] != " ":
            continue
        board[square] = player
        if player == "O":
            best = max(best, minimax(board, "X", alpha, beta))
            alpha = max(alpha, best)
        else:
            best = min(best, minimax(board, "O", alpha, beta))
            beta = min(beta, best)
        board[square] = " "
        if alpha >= beta:
            break
    return best

def computer_move(board):
    best = -2
    for square in range(9):
        if board[square] == " ":
            board[square] = "O"
            score = minimax(board, "X", -2, 2)
            board[square] = " "
            if score > best:
                best = score
                choice = square
    return choice

def show(board):
    cells = board.copy()
    for i in range(9):
        if cells[i] == " ":
            cells[i] = str(i + 1)
    for i in range(0, 9, 3):
        print(" / ".join(cells[i:i+3]))

board = [" "] * 9
show(board)
while outcome(board) is None:
    entry = input("Your square (1-9): ").strip()
    if entry not in list("123456789") or board[int(entry)-1] != " ":
        print("Choose an empty numbered square.")
        continue
    board[int(entry)-1] = "X"
    show(board)
    if outcome(board) is None:
        square = computer_move(board)
        board[square] = "O"
        print("Computer chooses", square + 1)
        show(board)
messages = {-1: "You win!", 0: "Draw.", 1: "You lose. Computer wins."}
print(messages[outcome(board)])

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

def fitness(board):
    n = len(board)
    return n * (n - 1) // 2 - conflicts(board)

def select(population):
    group = random.sample(population, 3)
    return max(group, key=fitness)

random.seed(1)
n = 8
population = []
for i in range(40):
    population.append(random_board(n))
best = max(population, key=fitness)
print("Initial best board (rows by column):", best)
history = [best]
print("Goal: place", n, "queens with zero attacking pairs.")
for generation in range(501):
    best = max(population, key=fitness)
    if fitness(best) > fitness(history[-1]):
        history.append(best)
    if conflicts(best) == 0 or generation == 500:
        break
    new_population = [best]
    while len(new_population) < len(population):
        mother = select(population)
        father = select(population)
        cut = random.randint(1, n - 1)
        child = mother[:cut] + father[cut:]
        if random.random() < 0.3:
            child[random.randrange(n)] = random.randrange(n)
        new_population.append(child)
    population = new_population
print("Iterations:", generation)
for board in history:
    print("Best so far:", board, "attacks:", conflicts(board))
if conflicts(best) == 0:
    print("Goal state:", best)
else:
    print("No solution found in 500 generations.")

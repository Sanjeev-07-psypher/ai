
import random

# Count attacking pairs
def heuristic(board):

    n = len(board)
    count = 0

    for i in range(n):
        for j in range(i + 1, n):

            if board[i] == board[j]:
                count += 1

            elif abs(board[i] - board[j]) == abs(i - j):
                count += 1

    return count


# Generate neighbouring boards
def get_neighbors(board):

    n = len(board)
    neighbors = []

    for i in range(n):
        for j in range(n):

            if board[i] != j:

                new_board = board[:]
                new_board[i] = j
                neighbors.append(new_board)

    return neighbors


# Display chessboard
def display(board):

    n = len(board)

    for i in range(n):
        for j in range(n):

            if board[j] == i:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Hill Climbing
def hill_climbing(n):

    board = [random.randint(0, n-1) for i in range(n)]
    steps = 0

    while True:

        current = heuristic(board)

        if current == 0:
            return board, steps

        neighbors = get_neighbors(board)

        best = board
        best_cost = current

        for state in neighbors:

            cost = heuristic(state)

            if cost < best_cost:
                best = state
                best_cost = cost

        if best == board:
            return board, steps

        board = best
        steps += 1


# Random Walk
def random_walk(n):

    board = [random.randint(0, n-1) for i in range(n)]
    steps = 0

    while heuristic(board) != 0:

        neighbors = get_neighbors(board)
        better = []

        for state in neighbors:

            if heuristic(state) < heuristic(board):
                better.append(state)

        if len(better) == 0:
            break

        board = random.choice(better)
        steps += 1

    return board, steps


# Random Restart
def random_restart(n):

    for i in range(1000):

        board, steps = hill_climbing(n)

        if heuristic(board) == 0:
            return board, steps, i + 1

    return board, steps, 1000


# Main Function

n = int(input("Enter number of queens: "))

if n < 1:
    print("Invalid input")

else:

    print("\n--- Hill Climbing ---")

    board, steps = hill_climbing(n)

    display(board)
    print("Conflicts:", heuristic(board))
    print("Steps:", steps)


    print("\n--- Random Walk ---")

    board, steps = random_walk(n)

    display(board)
    print("Conflicts:", heuristic(board))
    print("Steps:", steps)


    print("\n--- Random Restart ---")

    board, steps, restarts = random_restart(n)

    display(board)
    print("Conflicts:", heuristic(board))
    print("Steps:", steps)
    print("Restarts:", restarts)

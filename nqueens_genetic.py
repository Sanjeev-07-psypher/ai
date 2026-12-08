
import random

# checking conflicts
def fitness(board):

    count = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):

            if board[i] == board[j]:
                count += 1

            elif abs(board[i] - board[j]) == abs(i - j):
                count += 1

    return count


# selecting parent
def selection(population):

    best = random.choice(population)

    for i in range(2):
        x = random.choice(population)

        if fitness(x) < fitness(best):
            best = x

    return best


# creating child
def crossover(p1, p2):

    if len(p1) == 1:
        return p1[:]

    point = random.randint(1, len(p1) - 1)

    child = p1[:point] + p2[point:]

    return child


# changing random position
def mutation(board):

    board = board[:]

    if random.random() < 0.2:

        pos = random.randint(0, len(board) - 1)
        board[pos] = random.randint(0, len(board) - 1)

    return board


# displaying board
def display(board):

    n = len(board)

    for i in range(n):
        for j in range(n):

            if board[j] == i:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# genetic algorithm
def genetic(n):

    size = 100
    population = []

    for i in range(size):

        board = []

        for j in range(n):
            board.append(random.randint(0, n - 1))

        population.append(board)

    initial = population[0][:]

    for generation in range(5000):

        best = population[0]

        for board in population:

            if fitness(board) < fitness(best):
                best = board

        if fitness(best) == 0:
            return initial, best, generation

        new_population = [best[:]]

        while len(new_population) < size:

            p1 = selection(population)
            p2 = selection(population)

            child = crossover(p1, p2)
            child = mutation(child)

            new_population.append(child)

        population = new_population

    best = population[0]

    for board in population:
        if fitness(board) < fitness(best):
            best = board

    return initial, best, 5000


# taking input
n = int(input("Enter number of queens: "))

if n < 1:
    print("Invalid input")

elif n == 2 or n == 3:
    print("Solution does not exist")

else:

    initial, solution, iterations = genetic(n)

    print("\nInitial State:")
    display(initial)

    print("\nIterations:", iterations)

    if fitness(solution) == 0:

        print("\nGoal State (Solution Found):")
        display(solution)

    else:

        print("\nSolution not found!")
        print("Best board:")
        display(solution)
        print("Conflicts:", fitness(solution))

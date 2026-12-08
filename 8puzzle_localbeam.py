
# 8 Puzzle using Local Beam Search

def manhattan(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            value = state[i]

            current_row = i // 3
            current_col = i % 3

            goal_row = (value - 1) // 3
            goal_col = (value - 1) % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_pos = new_row * 3 + new_col

            new_state = list(state)

            new_state[zero], new_state[new_pos] = \
                new_state[new_pos], new_state[zero]

            neighbors.append(tuple(new_state))

    return neighbors


def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def beam_search(start, goal, k):

    beam = [(start, [start])]
    visited = set()
    visited.add(start)

    iterations = 0

    while beam and iterations < 1000:

        candidates = []

        for state, path in beam:

            if state == goal:
                return path, iterations

            neighbors = get_neighbors(state)

            for new_state in neighbors:

                if new_state not in visited:
                    visited.add(new_state)

                    new_path = path + [new_state]

                    if new_state == goal:
                        return new_path, iterations + 1

                    candidates.append((new_state, new_path))

        candidates.sort(key=lambda x: manhattan(x[0]))

        beam = candidates[:k]

        iterations += 1

    return None, iterations


# Main program

start = list(map(int, input("Enter 9 numbers (use 0 for blank): ").split()))

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

if len(start) != 9 or sorted(start) != list(range(9)):
    print("Invalid puzzle")
else:
    start = tuple(start)

    print("\nInitial State:")
    display(start)

    print("Goal State:")
    display(goal)

    k = 3

    path, iterations = beam_search(start, goal, k)

    print("Iterations:", iterations)

    if path:
        print("\nSolution Found!")
        print("Total Moves:", len(path) - 1)

        for i, state in enumerate(path):
            print("Step", i)
            display(state)

    else:
        print("Solution not found!")

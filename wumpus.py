
from collections import deque

grid = [
    ['S', '.', '.', '.'],
    ['.', '.', 'W', '.'],
    ['P', '.', 'P', '.'],
    ['.', '.', 'G', 'P']
]

n = 4

start = (0, 0)


# finding adjacent cells
def get_neighbors(pos):

    r, c = pos

    moves = [(-1,0), (1,0), (0,-1), (0,1)]

    neighbors = []

    for dr, dc in moves:

        nr = r + dr
        nc = c + dc

        if 0 <= nr < n and 0 <= nc < n:
            neighbors.append((nr, nc))

    return neighbors


# checking percepts
def get_percepts(pos):

    breeze = False
    stench = False

    for r, c in get_neighbors(pos):

        if grid[r][c] == 'P':
            breeze = True

        if grid[r][c] == 'W':
            stench = True

    glitter = (grid[pos[0]][pos[1]] == 'G')

    return breeze, stench, glitter


# finding gold
def solve():

    q = deque()
    q.append((start, [start]))

    visited = set()
    visited.add(start)

    while q:

        pos, path = q.popleft()

        print("Agent at:", pos)

        breeze, stench, glitter = get_percepts(pos)

        print("Breeze:", breeze)
        print("Stench:", stench)
        print("Glitter:", glitter)

        if glitter:
            return path

        # inference: no breeze and no stench means safe neighbors
        if not breeze and not stench:

            for cell in get_neighbors(pos):

                r, c = cell

                if cell not in visited and grid[r][c] == '.' or cell not in visited and grid[r][c] == 'G':

                    visited.add(cell)
                    q.append((cell, path + [cell]))

        else:
            print("Cannot infer neighboring cells as safe")

        print()

    return None


# main
print("Wumpus World")

path = solve()

if path:

    print("\nGold found!")
    print("Path:", path)
    print("Total moves:", len(path) - 1)

else:
    print("\nGold not found")

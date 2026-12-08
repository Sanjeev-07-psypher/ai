
from collections import deque

class VacuumAgent:

    def __init__(self, grid):
        self.grid = grid
        self.n = len(grid)
        self.x = 0
        self.y = 0
        self.actions = []

        # Find vacuum starting position
        for i in range(self.n):
            for j in range(self.n):
                if grid[i][j] == 'v':
                    self.x, self.y = i, j

    # Check whether goal is achieved
    def goal_reached(self):
        for row in self.grid:
            if 'd' in row:
                return False
        return True

    # Find nearest dirty room using BFS
    def find_dirty(self):

        q = deque([((self.x, self.y), [])])
        visited = {(self.x, self.y)}

        moves = [
            (-1, 0, "up"),
            (1, 0, "down"),
            (0, -1, "left"),
            (0, 1, "right")
        ]

        while q:

            (x, y), path = q.popleft()

            if self.grid[x][y] == 'd':
                return path

            for dx, dy, direction in moves:

                nx, ny = x + dx, y + dy

                if (0 <= nx < self.n and
                    0 <= ny < self.n and
                    (nx, ny) not in visited):

                    visited.add((nx, ny))
                    q.append(((nx, ny),
                              path + [(direction, nx, ny)]))

        return None

    # Clean current room
    def clean(self):

        self.grid[self.x][self.y] = 'c'

        action = f"Cleaned room ({self.x},{self.y})"
        self.actions.append(action)
        print(action)

    # Main goal-based agent
    def run(self):

        print("\nGoal-Based Vacuum Agent Started\n")

        while not self.goal_reached():

            path = self.find_dirty()

            if path is None:
                break

            for direction, nx, ny in path:

                self.x, self.y = nx, ny

                action = f"Move {direction} to ({nx},{ny})"
                self.actions.append(action)
                print(action)

            self.clean()

        print("\nGoal Achieved: All rooms are clean!")

        print("\nFinal Grid:")
        for row in self.grid:
            print(*row)

        print("\nAction Log:")
        for i, action in enumerate(self.actions, 1):
            print(i, action)


# Main Program
n = int(input("Enter grid size: "))

grid = []

print("v = vacuum, d = dirty, c = clean")

for i in range(n):
    grid.append(input().lower().split())

agent = VacuumAgent(grid)
agent.run()

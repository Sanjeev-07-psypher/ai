
from collections import deque

class VacuumAgent:

    def __init__(self, grid):
        self.grid = grid
        self.n = len(grid)
        self.x = 0
        self.y = 0

        # Internal state (memory)
        self.model = [['unknown' for j in range(self.n)] for i in range(self.n)]

        # Find vacuum starting position
        for i in range(self.n):
            for j in range(self.n):
                if grid[i][j] == 'v':
                    self.x, self.y = i, j

        self.model[self.x][self.y] = 'dirty' if grid[self.x][self.y] == 'd' else 'clean'

    # Update internal model
    def update_model(self):
        if self.grid[self.x][self.y] == 'd':
            self.model[self.x][self.y] = 'dirty'
        else:
            self.model[self.x][self.y] = 'clean'

    # Check whether all rooms are clean
    def goal_reached(self):
        for row in self.model:
            if 'dirty' in row or 'unknown' in row:
                return False
        return True

    # Find nearest dirty or unknown room using BFS
    def find_room(self):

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

            if self.model[x][y] in ['dirty', 'unknown']:
                return path

            for dx, dy, direction in moves:
                nx, ny = x + dx, y + dy

                if (0 <= nx < self.n and
                    0 <= ny < self.n and
                    (nx, ny) not in visited):

                    visited.add((nx, ny))
                    q.append(((nx, ny), path + [(direction, nx, ny)]))

        return None

    # Clean current room
    def clean(self):
        self.grid[self.x][self.y] = 'c'
        self.model[self.x][self.y] = 'clean'
        print(f"Cleaned room ({self.x},{self.y})")

    # Main function
    def run(self):

        print("\nModel-Based Vacuum Agent Started\n")

        while not self.goal_reached():

            # Update internal memory
            self.update_model()

            # Clean if current room is dirty
            if self.grid[self.x][self.y] == 'd':
                self.clean()

            path = self.find_room()

            if path is None:
                break

            for direction, nx, ny in path:
                self.x, self.y = nx, ny
                print(f"Move {direction} to ({nx},{ny})")

                # Update memory after movement
                self.update_model()

                if self.grid[self.x][self.y] == 'd':
                    self.clean()

        print("\nGoal Achieved: All rooms are clean!")

        print("\nFinal Grid:")
        for row in self.grid:
            print(*row)

        print("\nInternal Model:")
        for row in self.model:
            print(*row)


# Main Program
n = int(input("Enter grid size: "))

grid = []

print("v = vacuum, d = dirty, c = clean")

for i in range(n):
    grid.append(input().lower().split())

agent = VacuumAgent(grid)
agent.run()

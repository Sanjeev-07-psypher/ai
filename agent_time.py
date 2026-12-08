
from collections import deque

class VacuumAgent:
    def __init__(self, grid, time):
        self.grid = grid
        self.n = len(grid)
        self.time = time
        self.x = 0
        self.y = 0

        # Finding agent
        for i in range(self.n):
            for j in range(self.n):
                if grid[i][j] == 'v':
                    self.x, self.y = i, j
                    self.grid[i][j] = 'c'

    def goal_reached(self):
        for row in self.grid:
            if 'd' in row:
                return False
        return True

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
                nx = x + dx
                ny = y + dy

                if (0 <= nx < self.n and 0 <= ny < self.n
                    and (nx, ny) not in visited):

                    visited.add((nx, ny))
                    q.append(((nx, ny),
                              path + [(direction, nx, ny)]))

        return None

    def clean(self):
        self.grid[self.x][self.y] = 'c'
        self.time -= 1
        print(f"Cleaned room {self.x},{self.y}")
        print("Remaining Time:", self.time)

    def run(self):
        print("Time-Limited Vacuum Agent Started\n")

        while not self.goal_reached():

            path = self.find_dirty()

            if path is None:
                break

            # Check required time
            required = len(path) + 1

            if self.time < required:
                print("Not enough time to clean next room!")
                break

            # Move towards dirty room
            for direction, nx, ny in path:
                self.x = nx
                self.y = ny
                self.time -= 1

                print(f"Moved {direction}, Position {self.x},{self.y}")
                print("Remaining Time:", self.time)

            self.clean()

        if self.goal_reached():
            print("\nGOAL REACHED")
            print("All rooms cleaned")
        else:
            print("\nTime Limit Reached / Some rooms remain dirty")

        print("\nFinal Grid:")
        for row in self.grid:
            print(*row)


# Main Function
n = int(input("Enter grid size: "))

grid = []

print("v=vacuum, d=dirty, c=clean")

for i in range(n):
    grid.append(input().lower().split())

time = int(input("Enter available time: "))

agent = VacuumAgent(grid, time)
agent.run()

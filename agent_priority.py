
from collections import deque

class VacuumAgent:
    def __init__(self, grid, priority):
        self.grid = grid
        self.priority = priority
        self.n = len(grid)
        self.x = 0
        self.y = 0

        # Finding agent
        for i in range(self.n):
            for j in range(self.n):
                if grid[i][j] == 'v':
                    self.x, self.y = i, j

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

        best_path = None
        best_priority = -1

        while q:
            (x, y), path = q.popleft()

            if self.grid[x][y] == 'd':
                p = self.priority[x][y]

                if p > best_priority:
                    best_priority = p
                    best_path = path

            for dx, dy, direction in moves:
                nx = x + dx
                ny = y + dy

                if (0 <= nx < self.n and 0 <= ny < self.n
                    and (nx, ny) not in visited):

                    visited.add((nx, ny))
                    q.append(((nx, ny), path + [(direction, nx, ny)]))

        return best_path

    def clean(self):
        self.grid[self.x][self.y] = 'c'
        print(f"Cleaned room {self.x},{self.y}")

    def run(self):
        print("Priority-Based Vacuum Agent Started\n")

        while not self.goal_reached():
            path = self.find_dirty()

            if path is None:
                break

            for direction, nx, ny in path:
                self.x = nx
                self.y = ny
                print(f"Moved {direction}, Position {self.x},{self.y}")

            print("Cleaning room with priority:",
                  self.priority[self.x][self.y])

            self.clean()

        if self.goal_reached():
            print("\nGOAL REACHED")
            print("All rooms cleaned")
        else:
            print("\nSome rooms are still dirty")

        print("\nFinal Grid:")
        for row in self.grid:
            print(*row)


# Main Function
n = int(input("Enter grid size: "))

grid = []
print("v=vacuum, d=dirty, c=clean")

for i in range(n):
    grid.append(input().lower().split())

priority = []
print("\nEnter priority of each room:")

for i in range(n):
    priority.append(list(map(int, input().split())))

agent = VacuumAgent(grid, priority)
agent.run()

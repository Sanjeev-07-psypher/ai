
from collections import deque

class VacuumAgent:
    def __init__(self, grid, battery):
        self.grid = grid
        self.n = len(grid)
        self.battery = battery
        self.capacity = battery

        self.x = 0
        self.y = 0

        # Charging point
        self.cx = 0
        self.cy = 0

        # Finding agent
        for i in range(self.n):
            for j in range(self.n):
                if grid[i][j] == 'v':
                    self.x, self.y = i, j
                    self.cx, self.cy = i, j
                    self.grid[i][j] = 'c'

    def goal_reached(self):
        for row in self.grid:
            if 'd' in row:
                return False
        return True

    def find_path(self, tx, ty):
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

            if (x, y) == (tx, ty):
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

    def find_dirty(self):
        best_path = None

        for i in range(self.n):
            for j in range(self.n):
                if self.grid[i][j] == 'd':
                    path = self.find_path(i, j)

                    if path is not None:
                        if best_path is None or len(path) < len(best_path):
                            best_path = path

        return best_path

    def move(self, path):
        for direction, nx, ny in path:
            self.x = nx
            self.y = ny
            self.battery -= 1

            print(f"Moved {direction}, Position {self.x},{self.y}")
            print("Battery:", self.battery)

    def clean(self):
        self.grid[self.x][self.y] = 'c'
        self.battery -= 1

        print(f"Cleaned room {self.x},{self.y}")
        print("Battery:", self.battery)

    def recharge(self):
        print("\nReturning to charging point")

        path = self.find_path(self.cx, self.cy)
        self.move(path)

        self.battery = self.capacity
        print("Battery fully charged!\n")

    def run(self):
        print("Battery-Based Vacuum Agent Started\n")

        while not self.goal_reached():

            path = self.find_dirty()

            if path is None:
                break

            # Distance required to return to charger
            return_distance = abs(self.x - self.cx) + abs(self.y - self.cy)

            # Check battery required for cleaning and returning
            required = len(path) + 1 + (
                abs(self.x + (path[-1][1] - self.x) - self.cx)
                + abs(self.y + (path[-1][2] - self.y) - self.cy)
            ) if path else 1 + return_distance

            if self.battery < required:
                if self.battery >= return_distance:
                    self.recharge()
                else:
                    print("Battery too low to return!")
                    break

                # Check again after charging
                path = self.find_dirty()
                if path is None:
                    break

                return_distance = abs(self.x - self.cx) + abs(self.y - self.cy)

                if self.battery < len(path) + 1 + abs(path[-1][1] - self.cx) + abs(path[-1][2] - self.cy):
                    print("Battery capacity insufficient to clean remaining rooms!")
                    break

            self.move(path)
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

battery = int(input("Enter battery capacity: "))

agent = VacuumAgent(grid, battery)
agent.run()

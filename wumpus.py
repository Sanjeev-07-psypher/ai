
from collections import deque

def wumpus(grid):
    n = len(grid)
    q = deque([((0, 0), [(0, 0)])])
    visited = {(0, 0)}

    while q:
        (x, y), path = q.popleft()

        if grid[x][y] == 'G':
            print("Agent Path:", path)
            print("Result: Win")
            return

        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < n and 0 <= ny < n:
                if (nx, ny) not in visited and grid[nx][ny] not in ['W', 'P']:
                    visited.add((nx, ny))
                    q.append(((nx, ny), path + [(nx, ny)]))

    print("Agent Path: No safe path")
    print("Result: Lose")


def main():
    grid = [
        ['S', '.', '.', '.'],
        ['.', '.', 'W', '.'],
        ['P', '.', 'P', '.'],
        ['.', '.', 'G', 'P']
    ]

    wumpus(grid)


if __name__ == "__main__":
    main()

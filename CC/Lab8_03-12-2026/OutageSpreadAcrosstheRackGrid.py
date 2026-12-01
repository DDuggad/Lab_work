import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    r = int(data[0])
    c = int(data[1])
    grid = [list(map(int, data[2 + i])) for i in range(r)]

    q = deque()
    healthy = 0
    for i in range(r):
        for j in range(c):
            if grid[i][j] == 2:
                q.append((i, j))
            elif grid[i][j] == 1:
                healthy += 1

    if healthy == 0:
        print("0 0")
        return

    minutes = 0
    while q and healthy > 0:
        minutes += 1
        for _ in range(len(q)):
            x, y = q.popleft()
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < r and 0 <= ny < c and grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    healthy -= 1
                    q.append((nx, ny))

    if healthy > 0:
        print(f"-1 {healthy}")
    else:
        print(f"{minutes} 0")

if __name__ == "__main__":
    main()

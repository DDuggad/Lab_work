import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    R = int(data[0])
    C = int(data[1])
    grid = [data[2 + i].decode() for i in range(R)]

    if grid[0][0] == "#" or grid[R - 1][C - 1] == "#":
        print(-1)
        return

    if R == 1 and C == 1:
        print(0)
        return

    visited = [[False] * C for _ in range(R)]
    visited[0][0] = True
    q = deque([(0, 0, 0)])

    while q:
        r, c, d = q.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and not visited[nr][nc] and grid[nr][nc] == ".":
                if nr == R - 1 and nc == C - 1:
                    print(d + 1)
                    return
                visited[nr][nc] = True
                q.append((nr, nc, d + 1))

    print(-1)

if __name__ == "__main__":
    main()

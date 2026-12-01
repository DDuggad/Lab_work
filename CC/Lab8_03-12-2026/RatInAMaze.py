import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    g = data[1:1 + n]

    if g[0][0] == "0" or g[n - 1][n - 1] == "0":
        print(-1)
        return

    grid = [list(row) for row in g]
    res = []
    moves = (("D", 1, 0), ("L", 0, -1), ("R", 0, 1), ("U", -1, 0))

    def dfs(r, c, path):
        if r == n - 1 and c == n - 1:
            res.append("".join(path))
            return
        grid[r][c] = "0"
        for ch, dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == "1":
                path.append(ch)
                dfs(nr, nc, path)
                path.pop()
        grid[r][c] = "1"

    dfs(0, 0, [])

    if not res:
        print(-1)
    else:
        sys.stdout.write(f"{len(res)}\n" + "\n".join(res) + "\n")

if __name__ == "__main__":
    main()

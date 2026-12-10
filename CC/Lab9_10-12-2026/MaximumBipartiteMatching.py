import sys

def solve():
    readline = sys.stdin.buffer.readline
    first = readline().split()
    if not first:
        return
    n = int(first[0])
    m = int(first[1])
    e = int(first[2])
    if e == 0 or n == 0 or m == 0:
        print(0)
        return

    swap = n > m
    if swap:
        n, m = m, n

    adj = [[] for _ in range(n)]
    for _ in range(e):
        line = readline().split()
        u = int(line[0])
        v = int(line[1])
        if swap:
            adj[v].append(u)
        else:
            adj[u].append(v)

    match_r = [-1] * m
    vis = [0] * m
    step = 0

    def dfs(u):
        for v in adj[u]:
            if vis[v] != step:
                vis[v] = step
                if match_r[v] == -1 or dfs(match_r[v]):
                    match_r[v] = u
                    return True
        return False

    ans = 0
    for u in sorted(range(n), key=lambda x: len(adj[x])):
        for v in adj[u]:
            if match_r[v] == -1:
                match_r[v] = u
                ans += 1
                break
        else:
            step += 1
            if dfs(u):
                ans += 1

    print(ans)

if __name__ == "__main__":
    solve()

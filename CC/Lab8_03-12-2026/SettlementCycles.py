import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    m = int(data[1])

    adj = [[] for _ in range(n + 1)]
    radj = [[] for _ in range(n + 1)]
    p = 2
    for _ in range(m):
        u = int(data[p])
        v = int(data[p + 1])
        adj[u].append(v)
        radj[v].append(u)
        p += 2

    vis = [False] * (n + 1)
    order = []

    for start in range(1, n + 1):
        if vis[start]:
            continue
        vis[start] = True
        stack = [(start, 0)]
        while stack:
            u, idx = stack[-1]
            if idx < len(adj[u]):
                stack[-1] = (u, idx + 1)
                v = adj[u][idx]
                if not vis[v]:
                    vis[v] = True
                    stack.append((v, 0))
            else:
                stack.pop()
                order.append(u)

    vis = [False] * (n + 1)
    scc_count = 0
    max_size = 0

    for start in reversed(order):
        if vis[start]:
            continue
        scc_count += 1
        vis[start] = True
        stack = [start]
        size = 0
        while stack:
            u = stack.pop()
            size += 1
            for v in radj[u]:
                if not vis[v]:
                    vis[v] = True
                    stack.append(v)
        if size > max_size:
            max_size = size

    print(f"{scc_count} {max_size}")

if __name__ == "__main__":
    main()

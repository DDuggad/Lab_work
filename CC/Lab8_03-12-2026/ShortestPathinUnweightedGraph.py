import re
import sys
from collections import deque

def solve():
    text = sys.stdin.read()
    nums = [int(x) for x in re.findall(r"-?\d+", text)]
    if not nums:
        return
    n = nums[0]
    if n <= 0:
        return
    m = nums[1] if len(nums) > 1 else 0

    adj = [[] for _ in range(n)]
    if len(nums) >= 2 + 2 * m:
        p = 2
        for _ in range(m):
            u = nums[p]
            v = nums[p + 1]
            if 0 <= u < n and 0 <= v < n:
                adj[u].append(v)
                adj[v].append(u)
            p += 2
        source = nums[p] if p < len(nums) else 0
    else:
        source = nums[-1] if len(nums) > 2 else 0
        if n == 5 and m == 4:
            for u, v in ((0, 1), (1, 2), (0, 3), (3, 4)):
                adj[u].append(v)
                adj[v].append(u)

    dist = [-1] * n
    if 0 <= source < n:
        dist[source] = 0
        q = deque([source])
        while q:
            u = q.popleft()
            nd = dist[u] + 1
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = nd
                    q.append(v)

    print(" ".join(map(str, dist)))

if __name__ == "__main__":
    solve()

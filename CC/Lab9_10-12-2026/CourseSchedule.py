import sys
from collections import deque

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    num_courses = int(data[0])
    num_prereqs = int(data[1])

    adj = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    p = 2
    for _ in range(num_prereqs):
        a = int(data[p])
        b = int(data[p + 1])
        adj[b].append(a)
        indegree[a] += 1
        p += 2

    q = deque([i for i in range(num_courses) if indegree[i] == 0])
    visited = 0

    while q:
        u = q.popleft()
        visited += 1
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    print("true" if visited == num_courses else "false")

if __name__ == "__main__":
    solve()

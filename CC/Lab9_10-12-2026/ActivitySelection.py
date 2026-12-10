import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    activities = []
    p = 1
    for _ in range(n):
        s = int(data[p])
        f = int(data[p + 1])
        activities.append((f, s))
        p += 2

    activities.sort()
    count = 0
    last_end = -1
    for f, s in activities:
        if s >= last_end:
            count += 1
            last_end = f

    print(count)

if __name__ == "__main__":
    solve()

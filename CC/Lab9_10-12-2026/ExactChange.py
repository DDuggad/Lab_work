import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    target = int(data[1])
    coins = [int(x) for x in data[2:2 + n]]

    inf = target + 1
    best = [inf] * (target + 1)
    best[0] = 0

    for c in coins:
        for a in range(c, target + 1):
            cand = best[a - c] + 1
            if cand < best[a]:
                best[a] = cand

    print(-1 if best[target] == inf else best[target])

if __name__ == "__main__":
    main()

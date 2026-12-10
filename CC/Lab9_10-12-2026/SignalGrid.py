import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    r = int(data[0])
    c = int(data[1])
    nums = [int(x) for x in data[2:2 + r * c]]
    grid = [nums[i * c:(i + 1) * c] for i in range(r)]

    best = grid[0][0]
    for top in range(r):
        col = [0] * c
        for bot in range(top, r):
            row = grid[bot]
            run = 0
            for j in range(c):
                col[j] += row[j]
                run = col[j] if run < 0 else run + col[j]
                if run > best:
                    best = run

    print(best)

if __name__ == "__main__":
    main()

import sys

def solve():
    s = sys.stdin.read().strip()
    if not s:
        return
    chars = sorted(s)
    n = len(chars)
    used = [False] * n
    path = [""] * n
    res = []

    def backtrack(depth):
        if depth == n:
            res.append("".join(path))
            return
        for i in range(n):
            if used[i] or (i > 0 and chars[i] == chars[i - 1] and not used[i - 1]):
                continue
            used[i] = True
            path[depth] = chars[i]
            backtrack(depth + 1)
            used[i] = False

    backtrack(0)
    sys.stdout.write(" ".join(res) + "\n")

if __name__ == "__main__":
    solve()

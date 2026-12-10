import sys

def main():
    data = sys.stdin.read().split()
    if len(data) < 2:
        return
    s, t = data[0], data[1]
    if len(s) < len(t):
        s, t = t, s

    m = len(t)
    dp = list(range(m + 1))

    for ch1 in s:
        diag = dp[0]
        dp[0] += 1
        for j, ch2 in enumerate(t, 1):
            old = dp[j]
            if ch1 == ch2:
                dp[j] = diag
            else:
                dp[j] = 1 + min(diag, old, dp[j - 1])
            diag = old

    print(dp[m])

if __name__ == "__main__":
    main()

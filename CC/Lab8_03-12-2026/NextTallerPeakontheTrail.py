import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    head = int(data[1])
    value = [0] * n
    nxt = [0] * n
    p = 2
    for i in range(n):
        value[i] = int(data[p])
        nxt[i] = int(data[p + 1])
        p += 2

    ans = [0] * n
    stack = []
    curr = head
    idx = 0

    while curr != -1:
        val = value[curr]
        while stack and stack[-1][0] < val:
            _, prev_idx = stack.pop()
            ans[prev_idx] = val
        stack.append((val, idx))
        curr = nxt[curr]
        idx += 1

    print(" ".join(map(str, ans)))

if __name__ == "__main__":
    main()

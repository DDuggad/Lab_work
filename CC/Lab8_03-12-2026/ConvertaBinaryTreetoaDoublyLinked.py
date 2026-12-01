import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    m = int(data[0])
    tok = data[1:1 + m]

    val = [int(tok[0])]
    left = [-1]
    right = [-1]
    q = deque([0])
    i = 1

    while q and i < m:
        u = q.popleft()
        if i < m and tok[i] != b"N":
            idx = len(val)
            val.append(int(tok[i]))
            left.append(-1)
            right.append(-1)
            left[u] = idx
            q.append(idx)
        i += 1
        if i < m and tok[i] != b"N":
            idx = len(val)
            val.append(int(tok[i]))
            left.append(-1)
            right.append(-1)
            right[u] = idx
            q.append(idx)
        i += 1

    head = -1
    prev = -1
    stack = []
    curr = 0

    while curr != -1 or stack:
        while curr != -1:
            stack.append(curr)
            curr = left[curr]
        curr = stack.pop()
        nxt = right[curr]
        if prev == -1:
            head = curr
        else:
            right[prev] = curr
        left[curr] = prev
        prev = curr
        curr = nxt

    fwd = []
    p = head
    while p != -1:
        fwd.append(str(val[p]))
        p = right[p]

    bwd = []
    p = prev
    while p != -1:
        bwd.append(str(val[p]))
        p = left[p]

    sys.stdout.write(" ".join(fwd) + "\n" + " ".join(bwd) + "\n")

if __name__ == "__main__":
    main()

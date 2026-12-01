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
    k = int(data[p])

    L = 0
    curr = head
    while curr != -1:
        L += 1
        curr = nxt[curr]

    base = L // k
    extra = L % k
    curr = head
    out = []

    for i in range(k):
        size = base + (1 if i < extra else 0)
        if size == 0:
            out.append("EMPTY")
            continue
        vals = []
        for step in range(size):
            vals.append(str(value[curr]))
            if step < size - 1:
                curr = nxt[curr]
        next_head = nxt[curr]
        nxt[curr] = -1
        curr = next_head
        out.append(" ".join(vals))

    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()

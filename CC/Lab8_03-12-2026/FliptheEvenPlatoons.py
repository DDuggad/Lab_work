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

    prev = head
    g = 2
    while nxt[prev] != -1:
        curr = nxt[prev]
        cnt = 0
        while curr != -1 and cnt < g:
            curr = nxt[curr]
            cnt += 1

        if cnt % 2 == 0:
            group_head = nxt[prev]
            p_node = curr
            c_node = group_head
            for _ in range(cnt):
                tmp = nxt[c_node]
                nxt[c_node] = p_node
                p_node = c_node
                c_node = tmp
            nxt[prev] = p_node
            prev = group_head
        else:
            for _ in range(cnt):
                prev = nxt[prev]
        g += 1

    slots = []
    vals = []
    curr = head
    while curr != -1:
        slots.append(str(curr))
        vals.append(str(value[curr]))
        curr = nxt[curr]

    sys.stdout.write(" ".join(slots) + "\n" + " ".join(vals) + "\n")

if __name__ == "__main__":
    main()

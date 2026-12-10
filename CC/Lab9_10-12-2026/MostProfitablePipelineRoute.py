import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    root = int(data[1])
    value = [0] * n
    left = [0] * n
    right = [0] * n
    p = 2
    for i in range(n):
        value[i] = int(data[p])
        left[i] = int(data[p + 1])
        right[i] = int(data[p + 2])
        p += 3

    order = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        if left[u] != -1:
            stack.append(left[u])
        if right[u] != -1:
            stack.append(right[u])

    gain = [0] * n
    best = value[root]
    for u in reversed(order):
        lg = gain[left[u]] if left[u] != -1 and gain[left[u]] > 0 else 0
        rg = gain[right[u]] if right[u] != -1 and gain[right[u]] > 0 else 0
        total = value[u] + lg + rg
        if total > best:
            best = total
        gain[u] = value[u] + (lg if lg > rg else rg)

    print(best)

if __name__ == "__main__":
    main()

import random

data = [(15, 20, 50), (25, 30, 80), (20, 35, 75), (30, 38, 98), (10, 15, 35)]
F, T = ["+", "-", "*"], ["s", "a"]
h = 3
t = h * (2 - 1) + 1
P, G, Mr, Tr, Rr = 20, 60, 0.2, 0.2, 0.7

def decode(gene):
    nodes = [[gene[0], None, None]]
    idx, q = 1, 0
    while q < len(nodes):
        if nodes[q][0] in F:
            for side in (1, 2):
                nodes[q][side] = len(nodes)
                nodes.append([gene[idx], None, None])
                idx += 1
        q += 1
    def build(i):
        op, l, r = nodes[i]
        return op if op in T else f"({build(l)} {op} {build(r)})"
    return build(0)

def fitness(gene):
    expr = decode(gene)
    err = sum(abs(eval(expr, {}, {"s": s, "a": a}) - y) for s, a, y in data)
    return 1000 / (1 + err)

pop = [[random.choice(F + T) for _ in range(h)] + [random.choice(T) for _ in range(t)] for _ in range(P)]
best = max(pop, key=fitness)

for _ in range(G):
    next_pop = [best[:]]
    while len(next_pop) < P:
        p1 = max(random.sample(pop, 3), key=fitness)
        p2 = max(random.sample(pop, 3), key=fitness)
        cut = random.randint(1, h + t - 1)
        child = (p1[:cut] + p2[cut:]) if random.random() < Rr else p1[:]
        if random.random() < Mr:
            k = random.randrange(h + t)
            child[k] = random.choice(F + T) if k < h else random.choice(T)
        if random.random() < Tr:
            p = random.randrange(h + t - 1)
            pos = random.randrange(1, h)
            child = (child[:pos] + child[p:p + 2] + child[pos:])[:h] + child[h:]
        next_pop.append(child)
    pop = next_pop
    best = max(pop + [best], key=fitness)

formula = decode(best)
pred = eval(formula, {}, {"s": 22, "a": 32})
print("Best Chromosome:     ", "".join(best))
print("Evolved Formula:     ", formula)
print(f"Fitness Score:        {fitness(best):.2f}")
print(f"Monitor New Student (s=22, a=32) -> Predicted Score: {pred} ({'On Track' if pred >= 60 else 'At Risk'})")

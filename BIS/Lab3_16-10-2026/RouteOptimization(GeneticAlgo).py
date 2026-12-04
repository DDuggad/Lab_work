import random, math

P, Cr, Mr, G = 20, 0.8, 0.2, 100

cities = [(0, 0), (1, 5), (5, 2), (6, 6), (8, 3), (3, 7), (7, 1)]
S = len(cities)

def route_distance(route):
    return sum(math.dist(cities[route[i]], cities[route[(i + 1) % S]]) for i in range(S))

def fitness(route):
    return 1 / route_distance(route) 

pop = [random.sample(range(S), S) for _ in range(P)]

best = max(pop, key=fitness)

for _ in range(G):
    next_pop = [best[:]]

    while len(next_pop) < P:
        p1 = max(random.sample(pop, 3), key=fitness)
        p2 = max(random.sample(pop, 3), key=fitness)

        if random.random() < Cr:
            cut = random.randint(1, S - 1)
            head = p1[:cut]
            child = head + [city for city in p2 if city not in head]
        else:
            child = p1[:]

        if random.random() < Mr:
            i, j = random.sample(range(S), 2)
            child[i], child[j] = child[j], child[i]

        next_pop.append(child)

    pop = next_pop
    current_best = max(pop, key=fitness)
    if fitness(current_best) > fitness(best):
        best = current_best[:]

print(f"Best Route:    {best} -> {best[0]}")
print(f"Min Distance:  {route_distance(best):.2f}")
print(f"Fitness Value: {fitness(best):.4f}")

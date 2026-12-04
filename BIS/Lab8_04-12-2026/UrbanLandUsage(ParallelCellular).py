import random

R, C, G = 4, 4, 40
Cr, Mr = 0.8, 0.2

def norm(x):
    x = [max(0.1, v) for v in x]
    s = sum(x)
    return [v * 10 / s for v in x]

def fitness(x):
    r, c, g = x
    return 12 * r + 9 * c + 8 * g - r**2 - c**2 - g**2

grid = [[norm([random.random() for _ in range(3)]) for _ in range(C)] for _ in range(R)]

for _ in range(G):
    next_grid = [[None] * C for _ in range(R)]
    for i in range(R):
        for j in range(C):
            nbrs = [grid[(i - 1) % R][j], grid[(i + 1) % R][j], grid[i][(j - 1) % C], grid[i][(j + 1) % C]]
            mate = max(nbrs, key=fitness)
            cell = grid[i][j]
            child = norm([(cell[d] + mate[d]) / 2 for d in range(3)]) if random.random() < Cr else cell[:]
            if random.random() < Mr:
                k = random.randrange(3)
                child[k] += random.uniform(-0.5, 0.5)
                child = norm(child)
            next_grid[i][j] = child if fitness(child) > fitness(cell) else cell[:]
    grid = next_grid

best = max([cell for row in grid for cell in row], key=fitness)
print(f"Optimal Land Split (10 sq km): Residential={best[0]:.2f}, Commercial={best[1]:.2f}, Green={best[2]:.2f}")
print(f"Urban Livability Fitness:      {fitness(best):.2f}")

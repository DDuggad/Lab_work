import random

players = [
    ("Player A", 12, 8,  82, 15),
    ("Player B", 28, 14, 88, 10),
    ("Player C", 5,  18, 91, 22),
    ("Player D", 34, 16, 89, 12),
    ("Player E", 19, 11, 85, 18),
    ("Player F", 9,  6,  79, 30)
]
N = len(players) - 1 

S, T = 3, 20             
w, c1, c2 = 0.5, 1.5, 1.5 

def f(x):
    idx = round(x)
    _, goals, assists, pass_acc, tackles = players[idx]
    return (goals * 4) + (assists * 3) + (pass_acc * 2) + tackles

pos = [random.uniform(0, N) for _ in range(S)]
vel = [random.uniform(-1, 1) for _ in range(S)]

pbest = pos[:]

gbest = max(pbest, key=f)

for _ in range(T):
    for i in range(S):
        r1, r2 = random.random(), random.random()

        vel[i] = w * vel[i] + c1 * r1 * (pbest[i] - pos[i]) + c2 * r2 * (gbest - pos[i])

        pos[i] = pos[i] + vel[i]

        pos[i] = max(0, min(N, pos[i]))

        if f(pos[i]) > f(pbest[i]):
            pbest[i] = pos[i]

        if f(pos[i]) > f(gbest):
            gbest = pos[i]

best_idx = round(gbest)
print(f"Best Player Found : {players[best_idx][0]} (Index {best_idx})")
print(f"Fitness Value     : {f(gbest)}")

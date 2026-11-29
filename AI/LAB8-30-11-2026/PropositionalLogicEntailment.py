from itertools import product

def imp(a, b): return (not a) or b
def iff(a, b): return a == b

syms = input("Enter symbols (e.g. P Q R): ").split()
n = int(input("Enter number of KB statements: "))
kb = [input(f"KB {i+1}: ") for i in range(n)]
query = input("Enter query: ")

entails = True
print("\n" + " ".join(syms) + " | KB | Query")
for vals in product([False, True], repeat=len(syms)):
    env = dict(zip(syms, vals))
    env.update({'imp': imp, 'iff': iff})
    kb_val = all(eval(s, {}, env) for s in kb)
    q_val = eval(query, {}, env)
    row = " ".join('T' if v else 'F' for v in vals)
    print(f"{row} | {'T' if kb_val else 'F'}  | {'T' if q_val else 'F'}")
    if kb_val and not q_val:
        entails = False

print("\nResult:", "KB entails Query" if entails else "KB does NOT entail Query")

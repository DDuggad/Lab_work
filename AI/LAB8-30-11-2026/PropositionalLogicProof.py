def neg(l):
    return l[1:] if l.startswith('~') else '~' + l

def fmt(c):
    return " v ".join(sorted(c)) if c else "{}"

def resolve(c1, c2):
    res = []
    for l in c1:
        if neg(l) in c2:
            nc = (c1 - {l}) | (c2 - {neg(l)})
            if not any(neg(x) in nc for x in nc):
                res.append(frozenset(nc))
    return res

n = int(input("Enter number of KB clauses (CNF): "))
clauses = [frozenset(input(f"Clause {i+1}: ").split()) for i in range(n)]
query = input("Enter query literal: ").strip()
clauses.append(frozenset([neg(query)]))

def prove():
    while True:
        new = []
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                for r in resolve(clauses[i], clauses[j]):
                    if not r:
                        print(f"Resolved ({fmt(clauses[i])}) & ({fmt(clauses[j])}) -> {{}}")
                        return True
                    if r not in clauses and r not in new:
                        print(f"Resolved ({fmt(clauses[i])}) & ({fmt(clauses[j])}) -> {fmt(r)}")
                        new.append(r)
        if not new:
            return False
        clauses.extend(new)

print("\nResult:", "Query Proven (Contradiction)" if prove() else "Cannot Prove Query")

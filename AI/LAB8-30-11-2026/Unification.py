import re

def parse(s):
    t = re.findall(r'[A-Za-z0-9_]+|[(),]', s)
    def rd():
        tok = t.pop(0)
        if t and t[0] == '(':
            t.pop(0)
            args = []
            while t[0] != ')':
                args.append(rd())
                if t[0] == ',':
                    t.pop(0)
            t.pop(0)
            return (tok, args)
        return tok
    return rd()

def is_var(x):
    return isinstance(x, str) and x[0].islower()

def apply(x, s):
    if isinstance(x, tuple):
        return (x[0], [apply(a, s) for a in x[1]])
    return apply(s[x], s) if x in s else x

def occurs(v, x):
    if v == x:
        return True
    return isinstance(x, tuple) and any(occurs(v, a) for a in x[1])

def unify(x, y, s):
    if s is None:
        return None
    x, y = apply(x, s), apply(y, s)
    if x == y:
        return s
    if is_var(x):
        return None if occurs(x, y) else {**s, x: y}
    if is_var(y):
        return None if occurs(y, x) else {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x[1]) == len(y[1]):
        for a, b in zip(x[1], y[1]):
            s = unify(a, b, s)
        return s
    return None

def fmt(x):
    return f"{x[0]}({','.join(fmt(a) for a in x[1])})" if isinstance(x, tuple) else x

e1 = parse(input("Enter Expression 1: "))
e2 = parse(input("Enter Expression 2: "))
res = unify(e1, e2, {})

if res is None:
    print("Unification Failed")
else:
    mgu = ", ".join(f"{k}/{fmt(apply(v, res))}" for k, v in res.items())
    print(f"MGU: {{{mgu}}}")

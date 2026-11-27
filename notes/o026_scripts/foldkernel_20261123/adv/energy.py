import random, math, cmath, itertools
n = 128; H = n // 2; rng = random.Random(3)
def mono(e):
    e %= n; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def add(u, v): return [a + b for a, b in zip(u, v)]
def mul(u, v):
    r = [0] * H
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                if b:
                    k = i + j
                    if k < H: r[k] += a * b
                    else: r[k - H] -= a * b
    return r
def esym(S, j):
    out = [0] * H
    for c in itertools.combinations(S, j):
        out = add(out, mono(sum(c)))
    if j == 0: out = mono(0)
    return out
def det3(rows):
    d = [0] * H
    for perm, sg in (((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)):
        t = mul(mul(rows[0][perm[0]], rows[1][perm[1]]), rows[2][perm[2]])
        d = add(d, [sg * x for x in t])
    return d
def emb(u, t):
    z = cmath.exp(2j * math.pi * t / n); return sum(c * z ** i for i, c in enumerate(u))
thr = 2 ** (2 * 254.857 / H)
print(f"n={n}, phi={H}: energy threshold ||c||_2^2 < r^(2/phi) = {thr:.1f} certifies (|N| <= ||c||_2^phi < r)")
for t in (2, 3, 4):
    mx = 0; pars = 0.0; worst_norm = 0.0; cols_sets = list(itertools.combinations(range(t + 1), 3))
    for _ in range(300 if t < 4 else 80):
        pts = rng.sample(range(n), 3 * t); S = [pts[0:t], pts[t:2*t], pts[2*t:3*t]]
        for cols in cols_sets:
            rows = [[esym(Si, j) for j in cols] for Si in S]
            c = det3(rows)
            if not any(c): continue
            e2 = sum(x * x for x in c); mx = max(mx, e2)
            sig = [abs(emb(c, tt)) for tt in range(1, n, 2)]
            pars = max(pars, abs(sum(s * s for s in sig) / H - e2))
            worst_norm = max(worst_norm, sum(math.log2(s) for s in sig))
    print(f"  fibre size t={t}: max ||c||_2^2 over sample = {mx} (certified iff < {thr:.0f}: {mx < thr}); Parseval |mean|sigma|^2 - ||c||^2| max = {pars:.2e}; max log2|N| = {worst_norm:.1f} (log2 r = 254.86)")

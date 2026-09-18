"""Joint budget test: do consecutive records e_j(T), e_{j+1}(T) of ONE set vanish at a common sheet (prime ideal above a split p)
more or less often than records of independent sets?   Exact: norms by folding, factorisation, then sheet-by-sheet evaluation mod p.
  same   : windows (e_j, e_{j+1}) of the same pair-free T
  null   : (e_j(T), e_{j+1}(T')) with T' an independent set of the same size
Reported per class: windows, windows whose two norms share an odd prime, windows with a COMMON SHEET, and the mean alias mass
log2(p) * (#common sheets) per window.
"""
import sys, itertools, math, random, collections
sys.path.insert(0, 'experiments')
from ns1006i_td_lib import es
from ns1006k_budget import norm
def is_prime(m):
    if m < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0: return m == q
    d, s = m - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1): continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1: break
        else: return False
    return True
def rho(m):
    if m % 2 == 0: return 2
    while True:
        c = random.randrange(1, m); x = y = random.randrange(m); d = 1
        while d == 1:
            x = (x * x + c) % m; y = (y * y + c) % m; y = (y * y + c) % m; d = math.gcd(abs(x - y), m)
        if d != m: return d
def factor(m, out=None):
    out = out if out is not None else collections.Counter()
    if m == 1: return out
    if is_prime(m): out[m] += 1; return out
    d = rho(m); factor(d, out); factor(m // d, out); return out
ROOTS = {}
def sheets(n, p):
    """the n/2 primitive n-th roots of unity mod p (p = 1 mod n)."""
    if p not in ROOTS:
        g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
        w = pow(g, (p - 1) // n, p); ROOTS[p] = [pow(w, k, p) for k in range(1, n, 2)]
    return ROOTS[p]
def vanishing_sheets(n, a, p):
    return {w for w in sheets(n, p) if sum(c * pow(w, k, p) for k, c in enumerate(a) if c) % p == 0}
def run(n, t, nsets, seed):
    random.seed(seed); h = n // 2
    def rset():
        while True:
            T = sorted(random.sample(range(n), t))
            if not any((a + h) % n in T for a in T): return T
    data = []
    for _ in range(nsets):
        T = rset(); e = es(n, T); rec = []
        for j in range(1, t):
            N = abs(norm(list(e[j]))); odd = N >> ((N & -N).bit_length() - 1)
            ps = [p for p in factor(odd) if p % n == 1]
            rec.append({p: vanishing_sheets(n, e[j], p) for p in ps})
        data.append(rec)
    def score(pairs):
        W = share = common = 0; mass = 0.0
        for r1, r2 in pairs:
            W += 1; cp = set(r1) & set(r2)
            if cp: share += 1
            cs = sum(len(r1[p] & r2[p]) for p in cp)
            if cs: common += 1
            mass += sum(len(r1[p] & r2[p]) * math.log2(p) for p in cp)
        return W, share, common, mass / W
    same = [(d[j], d[j + 1]) for d in data for j in range(t - 2)]
    perm = list(range(nsets)); random.shuffle(perm)
    null = [(data[i][j], data[perm[i]][j + 1]) for i in range(nsets) if perm[i] != i for j in range(t - 2)]
    one = sum(sum(len(s) for s in r.values()) for d in data for r in d) / sum(len(d) for d in data)
    print(f"n={n} t={t}: {nsets} sets; mean alias sheets per record {one:.2f}")
    for name, pr in (("same T ", same), ("null   ", null)):
        W, s, c, m = score(pr)
        print(f"   {name}: windows {W:6d}   share a split prime {s:5d} ({100*s/W:5.2f}%)   COMMON SHEET {c:5d} ({100*c/W:5.2f}%)   alias mass/window {m:.3f} bits")
if __name__ == "__main__":
    run(16, 5, 3000, 1); run(16, 6, 3000, 2); run(32, 5, 2500, 3); run(32, 6, 2500, 4); run(32, 8, 1500, 5)

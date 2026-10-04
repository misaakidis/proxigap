# Per rung m (2m-gon): exact multiplicity e_m of Phi_{2m} = t^m+1 in G'', Newton height eta_m at slope 1/m (and the 3/8 block),
# near height eta_m - e_m, residue polynomial, and the reduced folded multiset (merge invariance: Klein completions dropped).
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resid import integer_G, analyse, f2_str
from collections import Counter
from fractions import Fraction

def exact_mult(f, m):
    # multiplicity of t^m + 1 in the Laurent polynomial f (dict exp->int)
    e = 0
    while True:
        r = {}
        for ex, g in f.items():
            q, rem = divmod(ex, m)
            r[rem] = r.get(rem, 0) + g * (-1) ** q
        if any(r.values()): return e
        # exact division by t^m + 1: f = (t^m+1) * h  -> h via long division on the polynomial part
        lo = min(f); P = [0] * (max(f) - lo + 1)
        for ex, g in f.items(): P[ex - lo] = g
        H = [0] * (len(P) - m)
        for i in range(len(P) - 1, m - 1, -1):
            c = P[i]; H[i - m] = c; P[i] -= c; P[i - m] -= c
        assert not any(P)
        f = {i + lo: g for i, g in enumerate(H) if g}
        e += 1

def reduced(ks, m):
    # classes mod m; within a class the two lifts mod 2m; Klein completions (one of each lift) drop; return multiset of |a-b|
    cls = {}
    for k in ks:
        r = k % (2 * m); c = min(r % m, (-r) % m)
        rp = r if r % m == c else (-r) % (2 * m)      # sign chosen so that rp = c mod m
        lift = (rp - c) // m                          # 0: lift c, 1: lift c + m (antipodal)
        cls.setdefault(c, [0, 0])[lift] += 1
    return sorted((abs(a - b) for a, b in cls.values() if a != b), reverse=True)

def report(ks, n0):
    f = integer_G(ks)
    w0, segs = analyse(ks, n0)
    rows = []
    for m in (2, 4, 8, 16, 32, 64, 128):
        e = exact_mult(f, m)
        eta = sum(H for s, L, H, p, fac in segs if s == Fraction(1, m))
        res = [f2_str(p) for s, L, H, p, fac in segs if s == Fraction(1, m)]
        rows.append((m, e, eta, eta - e, res, reduced(ks, m)))
    sunk = [(str(s), L, H) for s, L, H, p, fac in segs if s.numerator != 1]
    return w0, rows, sunk

if __name__ == "__main__":
    n0 = 64
    configs = [[61, 53, 13, -39, -31, 5, -27], [33, -19, 21, 49, 57, 41, -3], [-43, 49, 57, 5, 9, 37, 41],
               [21, 53, 9, -47, -3, 13, -31], [17, -31, 57, -23, -55, -39, 5], [29, -55, -3, 41, 13, -59, 45],
               [45, 61, 29, 9, 33, -23, -63], [-11, -27, -3, -59, 13, -19, 25], [57, -51, -35, -55, 53, 17, 5]]
    rng = random.Random(7)
    labels = [1 + 4 * j for j in range(16)]
    while len(configs) < 16:
        ks = [l + 64 * rng.randint(0, 1) for l in rng.sample(labels, 7)]
        configs.append(ks)
    for ks in configs:
        w0, rows, sunk = report(ks, n0)
        print(f"ks={ks} w0={w0} sunk blocks {sunk}")
        for m, e, eta, near, res, red in rows:
            if eta or e or m <= 64:
                print(f"   rung m={m:>3}: exact e={e:>2} height={eta:>2} near={near:>2} residue {res}  reduced folded multiset {red}")

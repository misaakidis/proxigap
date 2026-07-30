"""R79 (task #133) -- the matched-gamma sweep, and why it is degenerate.

The literal matched-gamma sweep (hold gamma = q/n fixed, scale q with n) is DEGENERATE for
this measurement: forcing is measured on same-fibre differences (collisions), and a collision
needs q < ~2t (a PTE pair of t-sets sharing q power sums); holding gamma fixed drives q up
while t stays, so at q >= t the syndrome is Newton-injective and NO collisions exist.  Measured:
n=32, q=6, t=4 has ZERO same-fibre pairs.

The prize escapes this because it is DOUBLY tuned (R76): small gamma = q/n = 1/256 AND
half-filling t = n/2 - q = 520192, so q = 4096 << t and it is deep in the collision regime.
To be prize-like at small n one must match BOTH ratios, i.e. t ~ n/2 -- but C(n, n/2) is
unenumerable past n = 32.  So the sweep cannot be made simultaneously prize-like and feasible.

What IS feasible and decisive: measure the threshold's dependence on n, q, t SEPARATELY on the
accessible grid, to learn whether R77's polynomial-in-n law is a law in n, in q, or in gamma.

Exact integer / F_2 arithmetic in every decision path.
"""
import itertools, collections, math
from fractions import Fraction

def is_prime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0: return False
        d += 2
    return True

def ordx(g, h):
    v = [x & 1 for x in g]
    if not any(v): return h
    o = 0
    while o < h:
        if sum(v) & 1: return o
        d = len(v) - 1
        while d >= 0 and v[d] == 0: d -= 1
        w = [0] * h; c = 0
        for i in range(d, 0, -1):
            c = (c + v[i]) & 1; w[i - 1] = c
        v = w; o += 1
    return o

def proot(n, p):
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1: return g
    return None

def sat(n, q, t, p):
    h = n // 2; g = proot(n, p)
    pw = [[pow(g, (r * i) % n, p) for i in range(n)] for r in range(1, q + 1)]
    fib = collections.defaultdict(list)
    for M in itertools.combinations(range(n), t):
        fib[tuple(sum(pw[r][i] for i in M) % p for r in range(q))].append(M)
    tot = nsat = 0
    for mem in fib.values():
        if len(mem) < 2: continue
        for A, B in itertools.combinations(mem, 2):
            c = [0] * n
            for a in A: c[a] += 1
            for b in B: c[b] -= 1
            tot += 1
            if ordx([c[y] + c[y + h] for y in range(h)], h) == h: nsat += 1
    return tot, (nsat / tot if tot else None)

def thr(n, q, t, cap=60000):
    p = n + 1; th = None; seen = 0; run = 0
    while p < cap:
        if is_prime(p) and (p - 1) % n == 0 and proot(n, p):
            tot, s = sat(n, q, t, p)
            if tot > 0:
                seen += 1
                if s == 1.0:
                    if th is None: th = p
                    run += 1
                else:
                    run = 0
                if th is not None and run >= 3: break
        p += 1
    return th, seen

if __name__ == '__main__':
    print("=== DEGENERACY CHECK: matched gamma = 3/16 with fixed t = 4 ===", flush=True)
    for n, q in ((16, 3), (32, 6), (64, 12)):
        tot, s = (None, None)
        # just count collisions at the smallest admissible prime
        p = n + 1
        while not (is_prime(p) and (p - 1) % n == 0 and proot(n, p)): p += 1
        tot, s = sat(n, q, 4, p)
        print("  n=%d q=%d t=4 (gamma=3/16), p=%d : #same-fibre pairs = %d  -> %s"
              % (n, q, p, tot, "collisions exist" if tot else "NO COLLISIONS (Newton-injective)"),
              flush=True)
    print(flush=True)
    print("=== THRESHOLD GRID, t = 4 fixed (least p with 100%% place-2 saturation) ===", flush=True)
    print(" n    q  gamma      thr p     log2 p", flush=True)
    for n in (16, 32, 64):
        for q in (1, 2, 3):
            th, seen = thr(n, q, 4)
            print("%3d  %2d  %-7s   %7s   %7s" % (
                n, q, str(Fraction(q, n)), th if th else "none",
                ("%.3f" % math.log2(th)) if th else "nan"), flush=True)
    print(flush=True)
    print("=== SAME n = 16, VARY t at fixed q = 2 (gamma = 1/8) ===", flush=True)
    for t in (3, 4, 5, 6):
        th, seen = thr(16, 2, t)
        print("  t=%d : thr p=%s  log2 p=%s" % (
            t, th if th else "none", ("%.3f" % math.log2(th)) if th else "nan"), flush=True)

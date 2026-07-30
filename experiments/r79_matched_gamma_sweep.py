"""R79 (task #133) -- the matched-gamma sweep.

R77 measured the forcing threshold as polynomial (log2 p ~ 2 log2 n - 1.65) but at VARYING
gamma (3/16, 3/32, 3/64), confounding domain size with band density.  This sweep holds
gamma = q/n FIXED (q = 3, 6, 12 at n = 16, 32, 64) and asks whether the polynomial law
survives -- which decides whether R77's lever is real at the prize's gamma = 1/256 or a
small-gamma artifact.

Forcing = saturation fraction of ord_{(X+1)}(c_fold mod 2) = phi(n) over all same-fibre
differences (R75's definition).  Exact integer / F_2 arithmetic in every decision path.
Memory: grouping dict up to 127 MB at n = 64 (C(64,4) = 635376); n = 128 handled separately
if reached.
"""
import itertools, collections, math, statistics as st
from fractions import Fraction
def gamma_str(q,n): return str(Fraction(q,n))

def is_prime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0: return False
        d += 2
    return True

def ord_xplus1(g, h):
    v = [x & 1 for x in g]
    if not any(v): return h
    o = 0
    while o < h:
        if sum(v) & 1: return o
        d = len(v) - 1
        while d >= 0 and v[d] == 0: d -= 1
        w = [0] * h
        carry = 0
        for i in range(d, 0, -1):
            carry = (carry + v[i]) & 1
            w[i - 1] = carry
        v = w
        o += 1
    return o

def prim_root(n, p):
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1:
            return g
    return None

def saturation(n, q, t, p):
    """(#same-fibre pairs, mean ord, saturation fraction).  Exact."""
    h = n // 2
    g = prim_root(n, p)
    pw = [[pow(g, (r * i) % n, p) for i in range(n)] for r in range(1, q + 1)]
    fib = collections.defaultdict(list)
    for M in itertools.combinations(range(n), t):
        fib[tuple(sum(pw[r][i] for i in M) % p for r in range(q))].append(M)
    ords = []
    for mem in fib.values():
        if len(mem) < 2: continue
        for A, B in itertools.combinations(mem, 2):
            c = [0] * n
            for a in A: c[a] += 1
            for b in B: c[b] -= 1
            cf = [c[y] + c[y + h] for y in range(h)]
            ords.append(ord_xplus1(cf, h))
    if not ords:
        return 0, None, None
    return len(ords), st.mean(ords), sum(1 for o in ords if o == h) / len(ords)

def threshold(n, q, t, cap=200000):
    """least admissible prime with 100% saturation; also record the trend."""
    trend = []
    p = n + 1
    thr = None
    while p < cap:
        if is_prime(p) and (p - 1) % n == 0 and prim_root(n, p):
            k, m, s = saturation(n, q, t, p)
            if k > 0:
                trend.append((p, k, m, s))
                if s == 1.0 and thr is None:
                    thr = p
                if thr is not None and len(trend) >= 3 and all(x[3] == 1.0 for x in trend[-3:]):
                    break
        p += 1
    return thr, trend

print("=" * 78)
print("MATCHED-gamma SWEEP: gamma = q/n = 3/16 held fixed, t = 4")
print("=" * 78)
print("  NOTE the provable threshold at fixed gamma: n(1+0.5 log2 2t)/ceil(q/2) is ~CONSTANT")
print("  in n (20.0, 26.7, 26.7 bits at n = 16, 32, 64) -- NOT exponential.  So at matched")
print("  gamma the honest comparison is measured-vs-CONSTANT, and R77's 'exponential provable")
print("  bound' was itself a fixed-q artifact.  The real question: does MEASURED stay flat?")
print()
print("   n    q   gamma    threshold p   log2 p   provable(bits)   first-p saturation trend")
cells = [(16, 3, 4), (32, 6, 4), (64, 12, 4)]
results = []
for n, q, t in cells:
    thr, trend = threshold(n, q, t)
    prov = n * (1 + 0.5 * math.log2(2 * t)) / math.ceil(q / 2)
    lg = math.log2(thr) if thr else float('nan')
    results.append((n, q, thr, lg, prov))
    tr = " ".join("%d:%.0f%%" % (p, 100 * s) for p, k, m, s in trend[:6])
    print("  n=%d q=%d gamma=%s : threshold p=%s  log2 p=%s  provable=%.1f bits | trend %s"
          % (n, q, gamma_str(q, n), ("%d" % thr) if thr else "none",
             ("%.3f" % lg) if thr else "nan", prov, tr))
print()
print("  VERDICT LOGIC (exact):")
if all(r[2] for r in results):
    lgs = [r[3] for r in results]
    ns = [math.log2(r[0]) for r in results]
    slope = (lgs[-1] - lgs[0]) / (ns[-1] - ns[0])
    print("   measured log2 p at n = 16, 32, 64 : %s" % ["%.3f" % x for x in lgs])
    print("   slope d(log2 p)/d(log2 n) at MATCHED gamma = %.3f" % slope)
    print("   R77's VARYING-gamma slope was 2.0 (p ~ n^2).  A matched-gamma slope near 0 means")
    print("   the n^2 law was the gamma changing, NOT the domain: the threshold is FLAT in n")
    print("   at fixed band density, so the prize's gamma = 1/256 is the controlling variable.")
    print("   A slope near 2 means the polynomial law is intrinsic and survives to the prize.")

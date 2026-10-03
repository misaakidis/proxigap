# (B) G/2 mod (1+i) == Q1_[1] Q2_[1] + Q1_[3] Q2_[3]  over F_2[t, 1/t]   and (A) the Tower Lemma on G'' = G/2.
import sys
from math import comb
from collections import defaultdict

def lp_mul(f, g):                      # Laurent polys over Z[i] as {exp: (re, im)}
    h = defaultdict(lambda: [0, 0])
    for e1, (a, b) in f.items():
        for e2, (c, d) in g.items():
            h[e1 + e2][0] += a * c - b * d; h[e1 + e2][1] += a * d + b * c
    return {e: tuple(v) for e, v in h.items() if v != [0, 0]}
def lp_add(f, g, s=1):
    h = defaultdict(lambda: [0, 0])
    for e, (a, b) in f.items(): h[e][0] += a; h[e][1] += b
    for e, (a, b) in g.items(): h[e][0] += s * a; h[e][1] += s * b
    return {e: tuple(v) for e, v in h.items() if v != [0, 0]}
def lp_scal(f, c): return {e: (c * a, c * b) for e, (a, b) in f.items()}
def lp_sub_it(f):                      # f(i t): multiply coefficient of t^k by i^k
    out = {}
    for e, (a, b) in f.items():
        r = e % 4
        out[e] = [(a, b), (-b, a), (-a, -b), (b, -a)][r]
    return out
def esym(xs):
    e = [{0: (1, 0)}]
    for x in xs:
        e = [e[0]] + [lp_add(e[k], lp_mul(e[k - 1], x)) for k in range(1, len(e))] + [lp_mul(e[-1], x)]
    return e

def build(ks):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [{k: (1, 0), -k: (1, 0)} for k in ks]
    e = esym(ys)
    a = {}; b = {}
    for j in range(m + 1):
        a = lp_add(a, lp_scal(e[2 * j], 2 ** (m - j))); b = lp_add(b, lp_scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = lp_add(lp_mul(e[1], a), b); Q2 = lp_add(lp_mul(e[3], a), lp_mul(e[2], b))
    tQ1 = lp_sub_it(Q1); tQ2 = lp_sub_it(Q2)
    G = lp_add(lp_add(lp_mul(Q2, tQ1), lp_mul(tQ2, Q1)), lp_scal(lp_mul(Q1, tQ1), 2 * (n1 - 1)))
    return Q1, Q2, G

def mod_1pi(f):                        # reduce Z[i] coefficients mod (1+i): a+bi -> (a+b) mod 2 ; returns set of exponents with coeff 1
    return {e for e, (a, b) in f.items() if (a + b) % 2}
def f2_mul(A, B):
    h = defaultdict(int)
    for e1 in A:
        for e2 in B: h[e1 + e2] ^= 1
    return {e for e, c in h.items() if c}
def ord_at_1(A):                       # (1+t)-adic order in F_2[t,1/t]
    if not A: return None
    lo = min(A); P = [0] * (max(A) - lo + 1)
    for e in A: P[e - lo] = 1
    w = 0
    while True:
        if sum(P) % 2: return w       # P(1) != 0
        # divide by (1+t)
        Qp = [0] * (len(P) - 1); c = 0
        for j in range(len(P) - 1):
            c ^= P[j]; Qp[j] = c
        P = Qp; w += 1

def val_level(f, m):                   # v_m(f(zeta_2m)) for f in Z[i][t,1/t], v(2) = m, via canonical pi-expansion in Z[i][pi]/((1+pi)^m + 1)
    g = [[0, 0] for _ in range(m)]
    for e, (a, b) in f.items():
        e %= 2 * m
        if e < m: g[e][0] += a; g[e][1] += b
        else: g[e - m][0] -= a; g[e - m][1] -= b
    best = None
    for j in range(m):
        ca = sum(g[k][0] * comb(k, j) for k in range(j, m)); cb = sum(g[k][1] * comb(k, j) for k in range(j, m))
        if ca or cb:
            # 2-adic valuation of ca + cb i in units where v(2) = m :  v(a+bi) = (number of (1+i) factors) * m/2
            z = (ca, cb); cnt = 0
            while (z[0] + z[1]) % 2 == 0:
                z = ((z[0] + z[1]) // 2, (z[1] - z[0]) // 2); cnt += 1     # divide by (1+i)
            w = j + cnt * m // 2
            if best is None or w < best: best = w
    return best

def horizon(f):
    """m*(f): smallest M such that for all m > M the valuation v_m(f) equals w0 (no ties): max over j<w0 of 2(w0-j)/cnt_j, from the Taylor
    expansion at t=1 of t^N f (N = -min exponent)."""
    lo = min(f); g = {e - lo: c for e, c in f.items()}; deg = max(g)
    r = []
    for j in range(deg + 1):
        ca = sum(a * comb(k, j) for k, (a, b) in g.items() if k >= j); cb = sum(b * comb(k, j) for k, (a, b) in g.items() if k >= j)
        cnt = None
        if ca or cb:
            z = (ca, cb); cnt = 0
            while (z[0] + z[1]) % 2 == 0:
                z = ((z[0] + z[1]) // 2, (z[1] - z[0]) // 2); cnt += 1
        r.append(cnt)
    w0 = next(j for j, c in enumerate(r) if c == 0)
    Ms = [2 * (w0 - j) / r[j] for j in range(w0) if r[j] is not None]
    return w0, (max(Ms) if Ms else 0)

if __name__ == "__main__":
    ks = eval(sys.argv[1])
    Q1, Q2, G = build(ks)
    assert all(a % 2 == 0 and b % 2 == 0 for (a, b) in G.values())
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    Gbar = mod_1pi(G2); q1 = mod_1pi(Q1); q2 = mod_1pi(Q2)
    split = lambda A, r: {e for e in A if e % 4 == r}
    pred = f2_mul(split(q1, 1), split(q2, 1)) ^ f2_mul(split(q1, 3), split(q2, 3))
    print("ks =", ks, "| shadow formula:", Gbar == pred, "| w0 =", ord_at_1(Gbar))
    print("   horizon of G/2:", horizon(G2))

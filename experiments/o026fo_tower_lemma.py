#!/usr/bin/env python3
r"""O026fo -- THE TOWER LEMMA AND THE MOD-2 SHADOW OF THE CERTIFICATE EQUATION: for fixed integer data the even half of the
reflection-class certificate equation at level 4 is one Laurent polynomial G''(t) over Z[i], evaluated at zeta_{2m} on the rung with m
points; its valuation equals the (1+t)-adic order w_0 of its reduction mod (1+i) on every rung m > m*, an explicit rung computed from
the Taylor coefficients at t = 1; the reduction is Q1_[1] Q2_[1] + Q1_[3] Q2_[3] over F_2; in the examples m* lies below the data's own
horizon, so each configuration is a non-certificate on its own rung and on every rung above by one finite computation   [P] + [T].

Draft notes/lanes/drafts/DRAFT_refl4_20261002.md, section 17.  Runtime ~25 s.  Exact arithmetic.

 (a) [P] TOWER LEMMA.  R in Z[i][t,1/t], t^N R = sum_j r_j (t-1)^j, w_0 = min{j : (1+i) does not divide r_j},
     m* = max_{j<w_0, r_j != 0} 2 (w_0 - j)/nu_{1+i}(r_j).  Then v_m(R(zeta_2m)) = w_0 (pi-units, v(2) = m) for every rung m > m*.
     Proof: the term j has valuation j + nu(r_j) m/2; the term w_0 has valuation w_0; the others exceed it when m > m*.
 (b) [P]+[T] SHADOW.  G = Q2(t) Q1(it) + Q2(it) Q1(t) + 2(n_1-1) Q1(t) Q1(it) is divisible by 2 coefficientwise, and
     G/2 mod (1+i) = Q1_[1] Q2_[1] + Q1_[3] Q2_[3] in F_2[t,1/t], where Q_[r] collects the exponents congruent to r mod 4.
 (c) [T] NUMBERS (balanced representatives k in (-n_0, n_0]):
       horizon 32, five pairs [-23,-15,-31,-3,21]: w_0(G/2) = 84, m* = 16; Q1: w_0 = 26, m* = 8;  v_m(G/2) = 84 at m = 32, 64, 128, 256.
       horizon 32, seven pairs [-31,29,25,9,-27,-15,-19]: w_0 = 108, m* = 16; Q1: 46, 16.
       horizon 64, seven pairs [-7,-31,-47,1,49,21,29]: w_0 = 140, m* = 32 (G/2 vanishes on the 32-gon, v = 140 on the 64-gon and above).
       horizon 64, seven pairs [61,53,13,-39,-31,5,-27]: w_0 = 92, m* = 16.
     In each case m* < horizon: the data is a certificate on no rung at all.
 (d) [C] (Steep): m*(G'') < horizon for every admissible data set.  Not proved; this is the base of the induction from the horizon.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import time
from math import comb
from collections import defaultdict

def lp_mul(f, g):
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
def lp_sub_it(f):
    return {e: [(a, b), (-b, a), (-a, -b), (b, -a)][e % 4] for e, (a, b) in f.items()}
def esym(xs):
    e = [{0: (1, 0)}]
    for x in xs:
        e = [e[0]] + [lp_add(e[k], lp_mul(e[k - 1], x)) for k in range(1, len(e))] + [lp_mul(e[-1], x)]
    return e
def build(ks):
    n1 = len(ks); m = (n1 - 1) // 2
    e = esym([{k: (1, 0), -k: (1, 0)} for k in ks])
    a = {}; b = {}
    for j in range(m + 1):
        a = lp_add(a, lp_scal(e[2 * j], 2 ** (m - j))); b = lp_add(b, lp_scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = lp_add(lp_mul(e[1], a), b); Q2 = lp_add(lp_mul(e[3], a), lp_mul(e[2], b))
    tQ1 = lp_sub_it(Q1); tQ2 = lp_sub_it(Q2)
    G = lp_add(lp_add(lp_mul(Q2, tQ1), lp_mul(tQ2, Q1)), lp_scal(lp_mul(Q1, tQ1), 2 * (n1 - 1)))
    return Q1, Q2, G
def mod_1pi(f): return {e for e, (a, b) in f.items() if (a + b) % 2}
def f2_mul(A, B):
    h = defaultdict(int)
    for e1 in A:
        for e2 in B: h[e1 + e2] ^= 1
    return {e for e, c in h.items() if c}
def nu_1pi(z):
    cnt = 0
    while (z[0] + z[1]) % 2 == 0:
        z = ((z[0] + z[1]) // 2, (z[1] - z[0]) // 2); cnt += 1
    return cnt
def taylor_data(f):
    lo = min(f); g = {e - lo: c for e, c in f.items()}; deg = max(g)
    r = []
    for j in range(deg + 1):
        ca = sum(a * comb(k, j) for k, (a, b) in g.items() if k >= j); cb = sum(b * comb(k, j) for k, (a, b) in g.items() if k >= j)
        r.append(None if not (ca or cb) else nu_1pi((ca, cb)))
    w0 = next(j for j, c in enumerate(r) if c == 0)
    ms = max([2 * (w0 - j) / r[j] for j in range(w0) if r[j] is not None] or [0])
    return w0, ms
def val_level(f, m):
    g = [[0, 0] for _ in range(m)]
    for e, (a, b) in f.items():
        e %= 2 * m
        if e < m: g[e][0] += a; g[e][1] += b
        else: g[e - m][0] -= a; g[e - m][1] -= b
    best = None
    for j in range(m):
        ca = sum(g[k][0] * comb(k, j) for k in range(j, m)); cb = sum(g[k][1] * comb(k, j) for k in range(j, m))
        if ca or cb:
            w = j + nu_1pi((ca, cb)) * m // 2
            if best is None or w < best: best = w
    return best

def main():
    t0 = time.time()
    cases = {(32, (-23, -15, -31, -3, 21)): (84, 16, 26, 8), (32, (-31, 29, 25, 9, -27, -15, -19)): (108, 16, 46, 16),
             (64, (-7, -31, -47, 1, 49, 21, 29)): (140, 32, None, None), (64, (61, 53, 13, -39, -31, 5, -27)): (92, 16, 30, 8)}
    for (n0, ks), (w0e, mse, w1e, ms1e) in cases.items():
        Q1, Q2, G = build(list(ks))
        assert all(a % 2 == 0 and b % 2 == 0 for (a, b) in G.values())
        G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
        q1 = mod_1pi(Q1); q2 = mod_1pi(Q2); split = lambda A, r: {e for e in A if e % 4 == r}
        assert mod_1pi(G2) == f2_mul(split(q1, 1), split(q2, 1)) ^ f2_mul(split(q1, 3), split(q2, 3)), "shadow formula"
        w0, ms = taylor_data(G2); assert (w0, ms) == (w0e, mse), (ks, w0, ms)
        if w1e is not None:
            w1, ms1 = taylor_data(Q1); assert (w1, ms1) == (w1e, ms1e), (ks, w1, ms1)
        assert ms < n0
        print(f"horizon {n0} {list(ks)}: shadow formula holds; w0(G/2) = {w0}, m* = {ms:.0f} < {n0}")
    G2 = {e: (a // 2, b // 2) for e, (a, b) in build([-23, -15, -31, -3, 21])[2].items()}
    for m in (32, 64, 128, 256):
        assert val_level(G2, m) == 84, m
    print("v_m(G/2) = 84 on the rungs m = 32, 64, 128, 256 for [-23,-15,-31,-3,21]")
    G2 = {e: (a // 2, b // 2) for e, (a, b) in build([-7, -31, -47, 1, 49, 21, 29])[2].items()}
    assert val_level(G2, 32) is None and val_level(G2, 64) == 140 and val_level(G2, 128) == 140
    print(f"[-7,-31,-47,1,49,21,29]: G/2 = 0 on the 32-gon, v = 140 on the 64- and 128-gons;  {time.time() - t0:.0f} s")
    print("Nothing here bounds anything at the prize parameters.  The prize is not proved.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
r"""O026fq -- (STEEP) AT THE HORIZON: the exact 2-adic valuation of the even half of the reflection-class certificate equation at level 4,
on the polygon the configuration lives on, equals the (1+t)-adic order of its characteristic-2 shadow Q1_[1] Q2_[1] + Q1_[3] Q2_[3];
equivalently the certificate polynomial has no zero in the 2-adic annulus of the admissible rungs   [T] on every configuration of the
32-gon with five and seven unpaired pairs and on samples of the 64- and 128-gons; [C] in general.

Draft notes/lanes/drafts/DRAFT_refl4_20261002.md, sections 17, 22-27.  Runtime ~20 s.  Exact arithmetic.

Setting.  t = zeta_{2n}; unpaired points t^{k_i}, k_i = 1 mod 4 distinct mod n; G = Q2(t)Q1(it) + Q2(it)Q1(t) + 2(n_1-1)Q1(t)Q1(it) over Z[i],
G'' = G/2; v_n(G''(zeta)) = 2 v(Q1) + v(Psi) in pi-units (v(2) = n), Psi = (kappa a)^+ - Lambda_sigma (harness o026fm).  Shadow:
Gbar = G'' mod (1+i) = Q1_[1] Q2_[1] + Q1_[3] Q2_[3] in F_2[t, 1/t], computed with unreduced exponents (balanced representatives in (-n, n]);
w_0 = ord_{t=1} Gbar.  Tower Lemma (o026fo): v_m(G'') = w_0 on every rung m above the stabilisation rung m*; (Steep) is m* < n, i.e.
v_n(G'') = w_0 on the configuration's own rung; by the Newton polygon this says no root of G''(1+rho) has 0 < nu(rho) <= 1/n.

 (a) [T] all 896 configurations of the 32-gon with five unpaired pairs and all 512 with seven: v_32(G'') = w_0.
 (b) [T] 60 random configurations of the 64-gon (n_1 = 7, 9) and 20 of the 128-gon (n_1 = 7): v_n(G'') = w_0.
 (c) [P] Consequence (section 27): for these configurations the even half is not zero on their own rung nor on any rung above, by one
     characteristic-2 computation; the general statement is conjectural.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026fm_psi_valuations import ring, esym, psi_data

def f2_mul(A, B):
    h = {}
    for a in A:
        for b in B: h[a + b] = h.get(a + b, 0) ^ 1
    return {e for e, c in h.items() if c}
def f2_add(*S):
    out = set()
    for s in S: out ^= s
    return out
def esym_f2(xs):
    e = [{0}]
    for x in xs:
        e = [e[0]] + [f2_add(e[k], f2_mul(e[k - 1], x)) for k in range(1, len(e))] + [f2_mul(e[-1], x)]
    return e
def ord_at_1(A):
    lo = min(A); P = [0] * (max(A) - lo + 1)
    for e in A: P[e - lo] = 1
    w = 0
    while True:
        if sum(P) % 2: return w
        Q = [0] * (len(P) - 1); c = 0
        for j in range(len(P) - 1):
            c ^= P[j]; Q[j] = c
        P = Q; w += 1
def w0_shadow(ks):
    n1 = len(ks); e = esym_f2([{k, -k} for k in ks])
    Q1 = f2_add(f2_mul(e[1], e[n1 - 1]), e[n1]); Q2 = f2_add(f2_mul(e[3], e[n1 - 1]), f2_mul(e[2], e[n1]))
    sp = lambda A, r: {x for x in A if x % 4 == r}
    return ord_at_1(f2_add(f2_mul(sp(Q1, 1), sp(Q2, 1)), f2_mul(sp(Q1, 3), sp(Q2, 3))))
def vG_exact(n, ks, R):
    vPsi, vLy, vVd = psi_data(n, ks, R)
    mul, add, mono, scal, tau, val = R
    n1 = len(ks); m = (n1 - 1) // 2
    e = esym([add(mono(k), mono(-k)) for k in ks], mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    return 2 * val(add(mul(e[1], a), b)) + vPsi

def main():
    t0 = time.time()
    n = 32; R = ring(n); labels = [1 + 4 * j for j in range(n // 4)]
    for n1 in (5, 7):
        count = 0
        for labs in itertools.combinations(labels, n1):
            for bits in itertools.product((0, 1), repeat=n1 - 1):
                ks = [labs[0]] + [l + n * bt for l, bt in zip(labs[1:], bits)]
                kb = [((k + n) % (2 * n)) - n for k in ks]
                assert w0_shadow(kb) == vG_exact(n, ks, R), ks
                count += 1
        print(f"(a) n=32 n1={n1}: {count} configurations, v_32(G'') == ord(Gbar)")
    rng = random.Random(17); tested = 0
    for n, n1s, S in ((64, (7, 9), 30), (128, (7,), 20)):
        R = ring(n); labels = [1 + 4 * j for j in range(n // 4)]
        for n1 in n1s:
            for _ in range(S):
                ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
                kb = [((k + n) % (2 * n)) - n for k in ks]
                assert w0_shadow(kb) == vG_exact(n, ks, R), (n, ks)
                tested += 1
    print(f"(b) {tested} sampled configurations on the 64- and 128-gons: v_n(G'') == ord(Gbar);  {time.time() - t0:.0f} s")
    print("Nothing here bounds anything at the prize parameters.  The prize is not proved.")

if __name__ == "__main__":
    main()

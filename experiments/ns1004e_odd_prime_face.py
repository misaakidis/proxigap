#!/usr/bin/env python3
"""NS1004 section 7 -- the odd-prime-power face: NS1003 s57's ground-state law holds at EVERY
prime, and the reason p = 2 is the hard one is one arithmetic accident.

SETTING.  T contained in Z/p^m with one element per coset of the order-p subgroup (the analogue of
fold-injectivity).  q := p^{m-1}; v normalised so v(1 - zeta) = 1 and v(p) = d := phi(p^m) = (p-1)q
-- one LAYER.  Depth := floor(v/d).  At p = 2 this is the campaign's setting with q = d = h.

(G-all)  THE GROUND-STATE LAW, ALL PRIMES  [P].  For H = [0,q) and 0 < l < q:

             v(e_l(H)) = q - p^{v_p(l)}.

     Proof.  The q-binomial theorem gives E_H(X) = prod_{s<q}(1 + zeta^s X)
     = sum_l zeta^{l(l-1)/2} [q choose l]_zeta X^l, so v(e_l(H)) = v([q choose l]_zeta) because
     zeta is a unit.  With [N choose l]_x = prod_{i=1..l}(x^{N-l+i} - 1)/(x^i - 1) and
     v(1 - zeta^a) = p^{v_p(a)} (checked below),

         v(e_l(H)) = sum_{j=0}^{l-1} p^{v_p(q-j)} - sum_{i=1}^{l} p^{v_p(i)}.

     For 0 < j < q we have v_p(q - j) = v_p(j) since q = p^{m-1} and v_p(j) < m-1; the j = 0 term
     is p^{v_p(q)} = q.  So with F(x) := sum_{t<=x} p^{v_p(t)} the first sum is q + F(l-1) and the
     second is F(l), whence v(e_l(H)) = q + F(l-1) - F(l) = q - p^{v_p(l)}.  QED

     At p = 2, q = h and this IS NS1003 s57's  v(e_l(H)) = h - 2^{v_2 l}.  s57 states it only for
     p = 2; the law is prime-independent.

(G-sec) IT HOLDS FOR EVERY FULL SECTION, not just H  [M].  Measured at p = 2,3,5 and several m:
     v(e_l(S)) = q - p^{v_p(l)} for every full section S, exactly.  At p = 2 this is strictly
     stronger than s67's  v(e_i(S)) >= h/2.  Not proved here.

(TEL)   THE TELESCOPING IDENTITY, ALL PRIMES  [P].  With omega = zeta^q of order p,

             prod_{i<p} E_S(omega^i X) = 1 - (-1)^{p^m} X^{p^m}

     for every full section S.  Proof: prod_{i<p}(1 + omega^i Y) = 1 - (-1)^p Y^p, applied at
     Y = zeta^s X, gives prod_i E_S(omega^i X) = prod_{s in S}(1 - (-1)^p zeta^{ps} X^p); and
     s -> ps carries a full section bijectively onto pZ/p^m, so the right side is the complete
     product over all q-th roots of unity, = 1 - (-1)^{p^m} X^{p^m}.  QED
     At p = 2 this is E_S(X)E_S(-X) = 1 - X^n, the identity s67 uses.

(GAP)   WHY p = 2 IS THE HARD PRIME.  By (G-all)/(G-sec), min_{0<l<q} v(e_l(S)) = q - p^{m-2}
     = d/p, and max_{0<l<q} v(e_l(S)) = q - 1.  In the complement expansion of section 1,
     e_j(T) = sum_{i<=j} (-1)^{j-i} e_i(S) h_{j-i}(W), the i = 0 term is +-h_j(W) with
     v(e_0) = 0, so the minimum over terms is at most q - 1.  A layer is d = (p-1)q.  Hence

         p = 2   : minimum <= d - 1        -- cancellation must bridge ONE UNIT to reach depth 1
         odd p   : minimum <= q - 1 ~ d/(p-1) -- cancellation must bridge a FACTOR (p-1)

     The cause is an arithmetic accident: p = 2 is the only prime with phi(p^m) = p^{m-1}, i.e.
     the only one where the ramification degree equals the fold size.  This is why depth exists at
     p = 2 and is not seen at any odd prime.

(DEP)   THE DEPTH CENSUS  [M].  With removed points -- the regime where depth appears -- p = 2
     produces depth-1 records, and p = 3, 5 produce none, with the maximum valuation staying well
     below one layer.  Measured, not proved: bounding the cancellation at odd p is the same kind
     of statement as (Theta1) at p = 2, only with a much larger gap to bridge.

Valuation algorithm: in Z[x]/Phi_{p^m} write alpha in the pi-basis, pi = 1 - zeta.  The values
d*v_p(c_k) + k are pairwise distinct modulo d, so there are no ties and
v(alpha) = min_k (d*v_p(c_k) + k) exactly.  At p = 2 this is the O lane's escape-digit law
(THE_BOOLEAN_CHART section 16 / O026 section 38, M.escape_digit_law, PROVED) with d = h; the
generalisation to every prime power is what this file adds, not the law.

Runtime: about 5 minutes.  The prize is not proved, and none of this bears on p = 2 beyond
explaining why it is the exceptional prime.
"""

from math import comb
import random


def make(p, m):
    q = p ** (m - 1)
    d = (p - 1) * q
    Phi = [0] * (d + 1)
    for i in range(p):
        Phi[i * q] = 1
    return q, d, Phi


def polymod(a, Phi, d):
    a = a[:]
    for k in range(len(a) - 1, d - 1, -1):
        c = a[k]
        if c:
            a[k] = 0
            for i in range(d + 1):
                if Phi[i]:
                    a[k - d + i] -= c * Phi[i]
    return (a + [0] * d)[:d]


def mul(a, b, Phi, d):
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    return polymod(r, Phi, d)


def vp(x, p):
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def val(a, p, d):
    c = [0] * d
    for i, ai in enumerate(a):
        if ai:
            for k in range(i + 1):
                c[k] += ai * comb(i, k) * (-1 if k % 2 else 1)
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = d * vp(ck, p) + k
            best = t if best is None else min(best, t)
    return best


def zpow(a, p, m, q, d, Phi):
    return polymod([0] * (a % (p ** m)) + [1], Phi, d)


def esym(exps, p, m, q, d, Phi):
    e = [[0] * d for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = zpow(s, p, m, q, d, Phi)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, Phi, d)
            e[j] = [e[j][i] + t[i] for i in range(d)]
    return e


def main():
    random.seed(9)
    CONDS = [(2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (3, 4),
             (5, 2), (5, 3), (7, 2), (11, 2), (13, 2)]

    # ---- the ingredient: v(1 - zeta^a) = p^{v_p(a)}
    for (p, m) in [(2, 4), (3, 3), (5, 2), (7, 2)]:
        q, d, Phi = make(p, m)
        for a in range(1, p ** m):
            one = [0] * d
            one[0] = 1
            za = zpow(a, p, m, q, d, Phi)
            assert val([one[i] - za[i] for i in range(d)], p, d) == p ** vp(a, p), (p, m, a)
    print("ingredient: v(1 - zeta^a) = p^{v_p(a)}  exact at p = 2,3,5,7")

    # ---- (G-all) the ground-state law, every prime
    for (p, m) in CONDS:
        q, d, Phi = make(p, m)
        E = esym(list(range(q)), p, m, q, d, Phi)
        for l in range(1, q):
            assert val(E[l], p, d) == q - p ** vp(l, p), (p, m, l)
    print("(G-all) v(e_l([0,q))) = q - p^{v_p(l)} exact at %d conductors over p = 2,3,5,7,11,13"
          % len(CONDS))

    # ---- (G-sec) the same law for every full section
    tot = 0
    for (p, m) in [(2, 4), (2, 5), (3, 3), (3, 4), (5, 2)]:
        q, d, Phi = make(p, m)
        for _ in range(8):
            S = [i + q * random.randrange(p) for i in range(q)]
            E = esym(S, p, m, q, d, Phi)
            for l in range(1, q):
                assert val(E[l], p, d) == q - p ** vp(l, p), ("G-sec", p, m, S, l)
                tot += 1
    print("(G-sec) [M] the same law holds for every full section tested (%d records)" % tot)

    # ---- (TEL) the telescoping identity
    for (p, m) in [(2, 4), (3, 3), (5, 2)]:
        q, d, Phi = make(p, m)
        n = p ** m
        for _ in range(4):
            S = [i + q * random.randrange(p) for i in range(q)]
            E = esym(S, p, m, q, d, Phi)
            prod = [[0] * d for _ in range(n + 1)]
            prod[0][0] = 1
            for i in range(p):
                new = [[0] * d for _ in range(n + 1)]
                for k in range(len(E)):
                    Ek = mul(E[k], zpow(i * q * k, p, m, q, d, Phi), Phi, d)
                    for kk in range(len(prod)):
                        if kk + k <= n and any(prod[kk]):
                            t = mul(prod[kk], Ek, Phi, d)
                            for z in range(d):
                                new[kk + k][z] += t[z]
                prod = new
            target = [[0] * d for _ in range(n + 1)]
            target[0][0] = 1
            target[n][0] = -1 if n % 2 == 0 else 1
            assert prod == target, ("TEL", p, m, S)
    print("(TEL) prod_{i<p} E_S(omega^i X) = 1 - (-1)^{p^m} X^{p^m}  on random full sections, p = 2,3,5")

    # ---- (GAP) the extremes, and the gap to a layer
    print("(GAP) min/max of v(e_l(S)) against the layer depth d:")
    for (p, m) in CONDS:
        q, d, Phi = make(p, m)
        lo = min(q - p ** vp(l, p) for l in range(1, q))
        hi = max(q - p ** vp(l, p) for l in range(1, q))
        assert lo == d // p, (p, m, lo, d // p)
        assert hi == q - 1
        print("    p=%2d m=%d : q=%3d d=%4d   min=%4d (= d/p)   max=%4d (= q-1)   layer gap = %4d"
              % (p, m, q, d, lo, hi, d - hi))

    # ---- (DEP) the depth census with removed points
    print("(DEP) [M] depth census with removed points (the regime where depth appears):")
    for (p, m, trials) in [(2, 5, 30), (3, 3, 30), (3, 4, 8), (5, 2, 30)]:
        q, d, Phi = make(p, m)
        dep = {}
        mx = 0
        for _ in range(trials):
            S = [i + q * random.randrange(p) for i in range(q)]
            for w in (1, 2, 3):
                if w >= q:
                    continue
                idx = sorted(random.sample(range(q), w))
                T = [s for k, s in enumerate(S) if k not in idx]
                E = esym(T, p, m, q, d, Phi)
                for j in range(1, len(T)):
                    v = val(E[j], p, d)
                    assert v is not None, ("(K1) FAILED", p, m, T, j)
                    mx = max(mx, v)
                    dep[v // d] = dep.get(v // d, 0) + 1
        print("    p=%2d m=%d : depth %s   max v = %d = %.2f d"
              % (p, m, dict(sorted(dep.items())), mx, mx / d))

    print("PASS: the ground-state law is prime-independent; p = 2 is the only prime whose")
    print("      minimum sits one unit below a layer, because phi(p^m) = p^{m-1} only at p = 2.")
    print("      The prize is not proved.")


if __name__ == "__main__":
    main()

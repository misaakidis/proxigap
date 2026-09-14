#!/usr/bin/env python3
"""NS1005 section 5 -- depth is the 2-adic content of the antipodal defect vector.

Harness only; nothing written to STATE.md or THE_SYNTHESIS.md.

THE CLAIM.  n = 2h, zeta = zeta_n, v(1-zeta) = 1, v(2) = h.  For T subset of Z/n put

    N_j(u) = #{S subset of T : |S| = j, sum(S) = u mod n},
    D_j(u) = N_j(u) - N_j(u+h)          for u < h          (the ANTIPODAL DEFECT)

Since q^h = -1 in Z[q]/(q^h+1) = Z[zeta], reduction gives e_j(T) = sum_{u<h} D_j(u) zeta^u,
i.e. D_j IS the power-basis coordinate vector of e_j.  Then, in two lines:

    if e_j = 2^c w with w not in 2Z[zeta], then v(e_j) = ch + v(w), and v(w) >= h iff
    w is in p^h = (2) -- contradiction (total ramification, e = phi(n) = h).  So v(w) < h and

        depth(e_j(T)) = floor(v(e_j(T))/h) = v_2(gcd_{u<h} D_j(u)).

    Sharper, with mu_k = +-sum_u C(u,k) D_j(u) the pi-basis coordinates: the matrix (C(u,k))
    is unitriangular hence unimodular over Z, so min_k v_2(mu_k) = v_2(gcd_u D_j(u)) =: g, and

        v(e_j(T)) = h*g + min{k : v_2(mu_k) = g},   the second term automatically in [0,h).

CONSEQUENCE -- the ladder becomes divisibility of INTEGERS, with NO wrapping correction
(s56's C_m = D_m + 2 D_{h+m} + 2[m >= h/2] D_{m+h/2} is absorbed into the definition of D_j):

    (K1)          <=>  D_j is not identically 0
    depth >= 1    <=>  2 | D_j(u) for every u
    (K1+) REFUTED <=>  4 | D_j(u) for every u  -- occurs at [0,32)\\{0,16}, j = 15
    (Theta1)      <=>  8 does NOT divide gcd_u (N_j(u) - N_j(u+h)), every pair-free T, every j

WHAT IS ASSERTED HERE.  (i) the coordinate identity e_j(T) = sum_u D_j(u) zeta^u, computed
independently by subset-sum counting; (ii) depth = v_2(gcd D_j); (iii) the exact form
v = h*g + min{k : v_2(mu_k) = g}; (iv) the four rows of the ladder above, including that the
refuted (K1+) really does show up as "4 | every defect" on s57's counterexample.

Runtime: a few minutes.  The prize is not proved.
"""

from itertools import combinations, product
from math import gcd
import random

from ns1005b_global_max import esym, val, v2, _pascal


def defects(T, h):
    """N_j(u) by direct subset-sum counting, then D_j(u) = N_j(u) - N_j(u+h), u < h."""
    n = 2 * h
    t = len(T)
    # M[j][u] = #{S : |S| = j, sum S = u mod n}
    M = [[0] * n for _ in range(t + 1)]
    M[0][0] = 1
    for s in T:
        for j in range(t, 0, -1):                 # descend so each element is used once
            row, dst = M[j - 1], M[j]
            for u in range(n):
                c = row[u]
                if c:
                    dst[(u + s) % n] += c
    return [[M[j][u] - M[j][(u + h) % n] for u in range(h)] for j in range(t + 1)]


def content(D):
    g = 0
    for x in D:
        g = gcd(g, abs(x))
    return g                      # 0 iff D is identically zero


def mu(D, h):
    """pi-basis coordinates mu_k = sum_u (-1)^k C(u,k) D(u)."""
    P = _pascal(h)
    out = [0] * h
    for u, du in enumerate(D):
        if du:
            Pu = P[u]
            for k in range(u + 1):
                out[k] += du * Pu[k]
    return out


def check(T, h, stats):
    n = 2 * h
    t = len(T)
    E = esym(T, h)
    Dall = defects(T, h)
    for j in range(1, t):
        D = Dall[j]
        # (i) the coordinate identity, computed two entirely different ways
        assert D == E[j], ("(i) coordinates", h, tuple(T), j, D, E[j])
        v = val(E[j], h)
        g = content(D)
        if g == 0:
            assert v is None, ("(K1) mismatch", h, tuple(T), j)
            stats["vanish"] += 1
            continue
        assert v is not None
        c = v2(g)
        # (ii) depth = v_2(content)
        assert v // h == c, ("(ii) depth", h, tuple(T), j, v // h, c)
        # (iii) the exact form
        mk = mu(D, h)
        assert min(v2(x) for x in mk if x) == c, ("(iii) min v2(mu) != v2(gcd)", h, tuple(T), j)
        kstar = min(k for k, x in enumerate(mk) if x and v2(x) == c)
        assert v == h * c + kstar, ("(iii) exact", h, tuple(T), j, v, h * c + kstar)
        assert 0 <= kstar < h
        stats["ok"] += 1
        stats["depth"][c] = stats["depth"].get(c, 0) + 1


def main():
    stats = {"ok": 0, "vanish": 0, "depth": {}}

    print("(1) EXHAUSTIVE at h = 8 -- all 3^8 fold-injective sets, every layer")
    h = 8
    for eps in product((0, 1, -1), repeat=h):
        T = [v + (h if e < 0 else 0) for v, e in enumerate(eps) if e != 0]
        if len(T) >= 2:
            check(T, h, stats)
    print("    %d records, 0 failures; depth histogram %s"
          % (stats["ok"], dict(sorted(stats["depth"].items()))))

    print("(2) SAMPLED at h = 16, 32 -- random fold-injective sets and all 1-2 point defects")
    random.seed(11)
    for h in (16, 32):
        sets = []
        for w in (1, 2):
            for W in combinations(range(h), w):
                sets.append([s for s in range(h) if s not in W])
        for _ in range(120):
            eps = [random.choice((0, 1, -1)) for _ in range(h)]
            sets.append([v + (h if e < 0 else 0) for v, e in enumerate(eps) if e != 0])
        for T in sets:
            if len(T) >= 2:
                check(T, h, stats)
        print("    h=%2d done" % h)

    print("(3) NON-pair-free sets, to exercise the vanishing row of the ladder")
    random.seed(13)
    for h in (8, 16):
        n = 2 * h
        for _ in range(60):
            k = random.randrange(2, min(h, 5) + 1)
            base = random.sample(range(h), k)
            T = sorted([s for b in base for s in (b, b + h)])   # antipodally closed
            check(T, h, stats)
    print("    %d vanishing records seen (D_j identically 0, i.e. (K1) would fail)"
          % stats["vanish"])

    print("(4) THE LADDER, on s57's refutation of (K1+): T = [0,32)\\{0,16} at n = 64, j = 15")
    h = 32
    T = [s for s in range(h) if s not in (0, 16)]
    D = defects(T, h)[15]
    g = content(D)
    v = val(esym(T, h)[15], h)
    print("    gcd of the antipodal defects = %d = 2^%d ; v = %d ; depth = %d"
          % (g, v2(g), v, v // h))
    assert v2(g) == 2 and v // h == 2, (g, v)
    print("    -> 4 divides every antipodal defect, and 8 does not: exactly (K1+) false,")
    print("       (Theta1) intact, read off integers with no ring arithmetic.")

    print()
    print("PASS: %d records, 0 failures. depth = v_2(gcd_u (N_j(u) - N_j(u+h))) on every one."
          % stats["ok"])
    print("      (Theta1) is: 8 never divides that gcd. The prize is not proved.")


if __name__ == "__main__":
    main()

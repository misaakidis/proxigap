"""Is the boundary kernel G_3 a genuinely super-annealed object, or is only
Mudgal's BOUND loose on a benign object?

G_3(mu_s) = #{ (A,B) disjoint 3-subsets of mu_s : e_1(A)=e_1(B), e_2(A)=e_2(B) }
          = sum_A Y_A,  Y_A = #{ c != 0 : prod_A(x) - c has exactly 3 roots in mu_s }
(the cubic level-set count; = the w=2, d=3 slice of the second moment, and the
d=w+1 term of gas_pair_lemma's factorization).  prod_A(x) = prod_{a in A}(x-a).

The MCA boundary check bounded G_3 ABOVE by Mudgal (grows 183 -> 1.5e6). But that
is the BOUND. The decisive question for whether the boundary needs NEW math:

  Does the ACTUAL G_3, condensate-subtracted (the GAS), stay ~ annealed?
   - If YES: the boundary is the SAME structure as the interior -- provable-poly
     enumerable condensate + annealed gas; only Mudgal's bound is loose, and a
     subgroup-aware bound (not new equidistribution) would close it.
   - If NO (even the gas is super-annealed): the object itself fails at the
     boundary => genuine new equidistribution math (the $1M kernel).

Annealed:  E[Y_A] ~ p * Poisson(s/p; 3) ~ s^3/(6 p^2);  G_3 ~ C(s,3)*s^3/(6p^2).

Reports per (p, s):  G_3/annealed,  max_A Y_A,  #{A: Y_A>=1},  and the
multiplicative structure of the top-Y_A triples (geometric-progression test:
are the heavy A the subgroup-compatible cubics?).
"""
import itertools
import numpy as np
from math import comb


def subgroup(p, s):
    assert (p - 1) % s == 0
    for g in range(2, p):
        h = pow(g, (p - 1) // s, p)
        H = {pow(h, i, p) for i in range(s)}
        if len(H) == s:
            # return as sorted list plus a generator of the subgroup
            return sorted(H), h
    raise RuntimeError


def run(p, s, regime, report_top=3):
    MU, h = subgroup(p, s)
    X = np.array(MU, dtype=np.int64)                     # the s subgroup elements
    idxof = {a: i for i, a in enumerate(MU)}
    triples = list(itertools.combinations(range(s), 3))
    C3 = len(triples)
    maxY = 0
    nY1 = 0
    G3 = 0
    top = []                                             # (Y_A, A) heap-ish
    for (i, j, k) in triples:
        a, b, c = X[i], X[j], X[k]
        # prod_A(x) = (x-a)(x-b)(x-c) mod p, vectorized over x in mu_s
        v = ((X - a) * (X - b) % p) * (X - c) % p        # length s, values in F_p
        # count level multiplicities among nonzero values (c=0 is A itself)
        vals, counts = np.unique(v, return_counts=True)
        # exactly-3-fold nonzero values:
        Y = int(np.sum((counts == 3) & (vals != 0)))
        G3 += Y
        if Y >= 1:
            nY1 += 1
        if Y > maxY:
            maxY = Y
        if Y >= 2:
            top.append((Y, (int(a), int(b), int(c))))
    annealed = C3 * (s ** 3) / (6 * p ** 2)
    top.sort(reverse=True)
    # geometric-progression test on heavy triples: is {a,b,c} a coset-like GP
    # (b/a == c/b in F_p, i.e. multiplicative 3-term AP inside the subgroup)?
    def is_gp(a, b, c):
        # test all orderings for a multiplicative progression a, a r, a r^2
        for x, y, z in itertools.permutations((a, b, c)):
            if (y * y - x * z) % p == 0:                 # y^2 = x z
                return True
        return False
    gp_heavy = sum(1 for Y, A in top if is_gp(*A))
    print(f"[{regime}] p={p} s={s} (s/sqrt(p)={s/p**0.5:.2f})  C(s,3)={C3}")
    print(f"    G_3(actual)={G3}   annealed={annealed:.2f}   G_3/annealed={G3/annealed:.2f}")
    print(f"    max_A Y_A={maxY}   #{{A:Y_A>=1}}={nY1} ({100*nY1/C3:.2f}% of triples)")
    print(f"    heavy (Y>=2): {len(top)} triples; {gp_heavy} are mult. 3-term APs "
          f"(y^2=xz) -- the subgroup-compatible cubics")
    if top[:report_top]:
        print(f"    top: {top[:report_top]}")
    print(flush=True)


if __name__ == "__main__":
    p = 1009  # p-1 = 1008 = 2^4 * 3^2 * 7
    print("=== BOUNDARY (s ~ sqrt p): where Mudgal's bound blows up ===")
    for s in [24, 28, 36, 42]:
        run(p, s, "boundary")
    print("=== MID / INTERIOR (s >> sqrt p): where interior gas is annealed ===")
    for s in [63, 84, 126]:
        run(p, s, "interior")
    print("Verdict key: if G_3/annealed stays O(1)-ish and heavy triples are the")
    print("few GP/condensate cubics, the boundary object is BENIGN (Mudgal loose).")
    print("If G_3/annealed grows with the GAS (non-GP triples), it's genuine.")

"""The decisive boundary test: is Lambda_max itself poly at the boundary, and is
the max fiber achieved by the mu_d-coset condensate?

We showed the SECOND MOMENT G_3 is benign (condensate = mu_3-cosets). But the
prize is Lambda_max = max_z X_z, X_z = #{m-subsets of mu_s : E_w(M)=z}, and a
poly 2nd moment only gives Lambda_max <= sqrt(poly*annealed). So measure the MAX
directly, at boundary params (s ~ sqrt p), across arities m, w=2:

  - Lambda_max vs annealed A = C(s,m)/p^w and vs poly*max(1,A)
  - the argmax value z* = (e_1,e_2), and whether the extremal-fiber m-subsets are
    coset/AP-structured (the condensate) or generic (would mean the max is NOT
    condensate-driven and the gas itself concentrates)

Decisive: if Lambda_max ~ poly*max(1,A) AND the max fiber is condensate, the list
challenge reduces to EXACT condensate enumeration + annealed gas -> potential
resolution. If the max is large on a GENERIC z, the gas itself concentrates ->
genuine hard core.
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
            return sorted(H), h
    raise RuntimeError


def coset_score(M, MU_set, h, p, s):
    """Heuristic structure test on the extremal fiber's m-subsets: fraction that
    are a union of mu_d-cosets / contain a 3-term multiplicative AP."""
    # test: does M contain a multiplicative 3-AP (y^2 = x z)?
    Ms = list(M)
    for x, y, z in itertools.combinations(Ms, 3):
        for a, b, c in itertools.permutations((x, y, z)):
            if (b * b - a * c) % p == 0:
                return True
    return False


def run(p, s, mlist):
    MU, h = subgroup(p, s)
    X = np.array(MU, dtype=np.int64)
    print(f"=== mu_{s} in F_{p}  (s/sqrt(p) = {s/p**0.5:.2f}) ===")
    for m in mlist:
        if comb(s, m) > 3_000_000:
            print(f"  m={m}: C(s,m)={comb(s,m)} too big, skip")
            continue
        from collections import defaultdict
        buckets = defaultdict(list)
        for comb_idx in itertools.combinations(range(s), m):
            sub = X[list(comb_idx)]
            e1 = int(sub.sum() % p)
            p2 = int((sub * sub).sum() % p)          # power sum; (e1,p2) <-> (e1,e2)
            buckets[(e1, p2)].append(comb_idx)
        Lam = max(len(v) for v in buckets.values())
        zstar = max(buckets, key=lambda k: len(buckets[k]))
        A = comb(s, m) / p**2
        # structure of the extremal fiber
        extremal = buckets[zstar]
        struct = sum(1 for c in extremal[:50] if coset_score(X[list(c)], set(MU), h, p, s))
        nsample = min(50, len(extremal))
        print(f"  m={m:2d}  C={comb(s,m):>8}  A={A:8.4f}  Lambda_max={Lam:>4}  "
              f"Lam/max(1,A)={Lam/max(1.0,A):6.2f}  z*={zstar}  "
              f"AP-structured extremal: {struct}/{nsample}")
    print(flush=True)


if __name__ == "__main__":
    run(401, 20, list(range(3, 11)))     # boundary: s=20 ~ sqrt(401)=20.0
    run(577, 24, list(range(3, 9)))      # boundary: s=24 ~ sqrt(577)=24.0
    print("Read: Lam/max(1,A) staying O(1)-small across m => Lambda_max poly.")
    print("AP-structured extremal high => the max IS the mu_d-coset condensate.")

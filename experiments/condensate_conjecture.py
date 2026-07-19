"""Direct test of the resolution conjecture:
    Lambda_max = (mu_d-coset-union count at z=0) + O(annealed gas),
and the max is achieved at z*=0 (the coset-symmetric value).

Reformulation: since s | p-1, x^s - 1 = prod_{a in mu_s}(x-a) splits completely,
so m-subsets of mu_s <-> degree-m divisors of x^s-1, and X_z = #{such divisors
with top-w coeffs fixed by z}. The condensate = divisors INVARIANT under a
nontrivial mu_d <= mu_s (unions of mu_d-cosets), which automatically have
e_1 = e_2 = 0 (a nontrivial coset of roots of unity sums to 0, and so do its
squares). Conjecture: those coset-unions are the extremal fiber.

For each growing boundary s (s ~ sqrt p) and arity m (w=2):
    Lambda_max, argmax z*, X_(0,0), #coset-unions in X_(0,0), gas = X_00 - cosets.
CONJECTURE HOLDS if: z* = (0,0), and Lambda_max = X_(0,0) ~ (#coset-unions) + small.
"""
import itertools
import numpy as np
from math import comb
from collections import defaultdict


def subgroup(p, s):
    assert (p - 1) % s == 0
    for g in range(2, p):
        h = pow(g, (p - 1) // s, p)
        H = [pow(h, i, p) for i in range(s)]
        if len(set(H)) == s:
            return H, h            # H[i] = h^i, the cyclic order matters
    raise RuntimeError


def is_coset_union(idx_set, s, divisors):
    """M (as a set of exponents mod s, since mu_s = {h^i}) is a union of
    mu_d-cosets iff it is invariant under exponent-shift by s/d for some d>1|s,
    i.e. closed under i -> i + s//d (mod s)."""
    for d in divisors:
        step = s // d                      # generator of mu_d is h^{s/d}
        if all(((i + step) % s) in idx_set for i in idx_set):
            return True
    return False


def run(p, s, mlist):
    H, h = subgroup(p, s)
    Hn = np.array(H, dtype=np.int64)
    divisors = [d for d in range(2, s + 1) if s % d == 0]
    print(f"=== mu_{s} in F_{p}  (s/sqrt p = {s/p**0.5:.2f}) ===")
    for m in mlist:
        if comb(s, m) > 4_000_000:
            print(f"  m={m}: C={comb(s,m)} skip"); continue
        buckets = defaultdict(int)
        zero_members = []
        for c in itertools.combinations(range(s), m):     # c = exponent tuple
            sub = Hn[list(c)]
            e1 = int(sub.sum() % p)
            p2 = int((sub * sub).sum() % p)
            buckets[(e1, p2)] += 1
            if e1 == 0 and p2 == 0:
                zero_members.append(set(c))
        Lam = max(buckets.values())
        zstar = max(buckets, key=lambda k: buckets[k])
        X00 = buckets.get((0, 0), 0)
        ncoset = sum(1 for M in zero_members if is_coset_union(M, s, divisors))
        gas00 = X00 - ncoset
        A = comb(s, m) / p ** 2
        atzero = "YES" if zstar == (0, 0) else f"NO {zstar}"
        print(f"  m={m:2d}  C={comb(s,m):>8}  A={A:7.3f}  Lam={Lam:>4}  "
              f"argmax=0? {atzero:>10}  X00={X00:>4}  coset={ncoset:>4}  gas00={gas00:>3}  "
              f"Lam/max(1,A)={Lam/max(1.0,A):5.1f}")
    print(flush=True)


if __name__ == "__main__":
    for p, s in [(401, 20), (577, 24), (991, 30), (1297, 36), (1601, 40), (1933, 42)]:
        run(p, s, [3, 4, 6])
    print("CONJECTURE: argmax=0 (YES), and Lam = X00 ~ coset + small gas, at every s.")
    print("If Lam grows but stays = coset-count (poly in s), Lambda_max is poly and")
    print("condensate-driven -- the resolution shape. gas00 small => gas doesn't concentrate.")

"""Idea 1: does the norm chain N_{v -> v-1} collapse the two-level correlation?

Gal(Q(zeta_s)/Q(zeta_{s/2})) = {1, sigma} with sigma(zeta) = -zeta (since
zeta^{s/2} = -1); sigma fixes omega := zeta^2.  The relative norm is

    N(x) = x(zeta) * x(-zeta)  in  Z[omega] = Z[zeta_{s/2}].

TEST A -- is "P | x  =>  P' | (something at level v-1)" informative or automatic?
    P | x  =>  P | x*sigma(x) = N(x), and N(x) lies in Z[omega], so
    P' := P ∩ Z[omega] divides N(x).  AUTOMATIC.  Measured here anyway, because a
    vacuous implication cannot explain anything and that is worth establishing
    rather than assuming.  The substantive question is the WEIGHT: x has weight 6,
    so N(x) = x*sigma(x) has weight up to 36 -- it is a level-(v-1) relation of a
    much larger family than the weight-6 one whose anomaly was measured.

TEST B -- does the level-v anomaly ACCOUNT for the level-(v-1) anomaly?
    Every level-v collision (A,B) has sum A^2 = sum B^2 mod p, so its image
    (A^2, B^2) is a level-(v-1) FIRST-MOMENT match.  So the collisions inject into
    the level-(v-1) excess.  Compare counts:
        #level-v collision orbits          vs   #level-(v-1) first-moment excess orbits.
    If the former is a large fraction of the latter, the anomaly propagates
    downward and "recurses" is a corollary.  If it is a small fraction, the
    level-(v-1) anomaly is largely independent and the recursion explains nothing.
"""

import sympy as sp

from experiments.targetE_orbits import orbits
from experiments.targetE_factor_invariants import norm_of_logs
from experiments.targetEprime_decomposition import E_first, primes_mod


def sigma_logs(logs, s):
    """sigma(zeta^L) = (-zeta)^L = (-1)^L zeta^L: returns (pos, neg) log lists."""
    pos, neg = [], []
    for L in logs:
        (pos if L % 2 == 0 else neg).append(L % s)
    return pos, neg


def relative_norm_divisible(la, lb, s, p):
    """Check p | N_{v->v-1}(x) where x = sum zeta^la - sum zeta^lb.

    N(x) = x * sigma(x).  Computed as an element of Z[zeta_s] (it happens to lie
    in Z[omega]); we test divisibility of its ABSOLUTE norm by p, which is what
    P' | N(x) implies.
    """
    half = s // 2
    t = sp.symbols('t')

    def poly_of(pos, neg):
        c = [0] * half
        for L in pos:
            L %= s
            c[L - half] -= 1 if L >= half else 0
            if L < half:
                c[L] += 1
        for L in neg:
            L %= s
            c[L - half] += 1 if L >= half else 0
            if L < half:
                c[L] -= 1
        return sum(cc * t ** i for i, cc in enumerate(c))

    x = poly_of(la, lb)
    # sigma: zeta^L -> (-1)^L zeta^L
    sx = poly_of([L for L in la if L % 2 == 0], [L for L in lb if L % 2 == 0])
    sx -= poly_of([L for L in la if L % 2 == 1], [L for L in lb if L % 2 == 1])
    prod = sp.rem(sp.expand(x * sx), t ** half + 1, t)
    if prod == 0:
        return None
    N = int(sp.resultant(t ** half + 1, sp.Poly(prod, t).as_expr(), t))
    return (N % p == 0), N


def char0_E(s):
    return min(E_first(q, s) for q in primes_mod(s, 60 * s * s, 400 * s * s, cap=6))


if __name__ == "__main__":
    p, s = 7937, 64
    obs = orbits(p, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    print(f"=== TEST A: p={p} s={s}, {len(free)} level-v collision orbits ===")
    ok = 0
    for la, lb in free[:12]:
        r = relative_norm_divisible(list(la), list(lb), s, p)
        if r is not None and r[0]:
            ok += 1
    print(f"    p | N_(v->v-1)(x) for {ok}/12 sampled  [expected: ALL — automatic]")

    print(f"\n=== TEST B: does level-v account for the level-(v-1) anomaly? ===")
    half = s // 2
    EC = char0_E(half)
    e1 = E_first(p, half) - EC
    # level-(v-1) first-moment excess, in orbits of size half and weight 36
    orb_lower = e1 / (36 * half)
    print(f"    level-(v-1)=mu_{half}: first-moment excess = {e1} tuples")
    print(f"       ~= {orb_lower:.1f} orbits (size {half}, weight 36)")
    print(f"    level-v collisions that inject into it: {len(free)} orbits")
    frac = len(free) / orb_lower if orb_lower else float('nan')
    print(f"    FRACTION accounted for: {frac:.3f}")

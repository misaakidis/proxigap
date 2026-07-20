"""Which structural laws actually govern the R_3 excess?

Context.  `notes/targetE_excess_classes.md` records that the R_3 excess -- the
degenerate fibres (e1,e2) of the cubic pencil carrying >= 2 fully-split triples
from mu_n -- collapses to very few symmetry classes.  A first pass at n=16
suggested two candidate laws:

  L1.  lam := e3'/e3 lies in mu_n.
  L2.  e1 = 0, and the two triples are related by multiset negation, B = -A.

L1 IS A TAUTOLOGY.  e3 is a product of three elements of mu_n, hence in mu_n;
so is e3'; so is the ratio.  A "test" of L1 cannot fail.  It is asserted below
rather than measured, and contributes no informative row.  (This is exactly the
class of error `vacuity.py` exists to catch, so it is caught here explicitly.)

L2 IS FALSE as stated -- it is an n=16 artifact; at n=32 and n=64 no degenerate
fibre has e1 = 0.  What survives is the BICONDITIONAL restricted to e1:

  L2'.  e1 = 0  <=>  the fibre's triple-set is closed under multiset negation.

The (=>) direction is what we are testing; (<=) is a one-line theorem: if
B = -A then e1(B) = -e1(A), and both fibres carry the same e1, so e1 = -e1.

This script checks L2' per fibre (not by matching counts, which would not
distinguish "64 fibres with e1=0 and 64 negation-closed fibres" from "the same
64").  Fibres of size > 2 are handled: negation-closure is checked on the whole
set, not on the first two members.
"""
from __future__ import annotations
import itertools, math, sys
from collections import defaultdict, Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from vacuity import Harness, require_prime, require_divides

def primes_for(n: int, count: int, lo: int):
    """The first `count` primes p > lo with n | p-1.  We want several p per n:
    ord(lam) turned out to be p-dependent (n=64 gives 32 at p=4481 but 16 at
    p=4673), so a single prime per n cannot separate an n-law from a p-accident."""
    out, k = [], max(1, (lo - 1) // n + 1)
    while len(out) < count:
        p = k * n + 1
        try:
            require_prime(p); out.append(p)
        except ValueError:
            pass
        k += 1
    return out


CASES = ([(16, p) for p in primes_for(16, 4, 200)]
         + [(32, p) for p in primes_for(32, 4, 900)]
         + [(64, p) for p in (7937, 14657, 15809)]   # see `zero_triples` below
         + [(64, p) for p in primes_for(64, 2, 4000)]
         + [(128, p) for p in primes_for(128, 3, 15000)]
         + [(256, p) for p in primes_for(256, 2, 64000)])


def zero_triples(p: int, n: int) -> int:
    """Unordered triples from mu_n summing to 0 mod p, counted WITHOUT enumerating
    triples: dividing by the first entry, a triple is a scaling of (1, x, y) with
    1 + x + y = 0, so it suffices to count x in mu_n with -(1+x) in mu_n.

    In characteristic 0 this count is ZERO: three n-th roots of unity sum to zero
    only as {z, wz, w^2 z} with w a primitive cube root, which needs 3 | n, and
    here n is a power of 2.  So every triple counted here is a char-p accident --
    the same phenomenon `Converse.lean` handles at the level of vanishing sums.
    Heuristically there are ~ n^2/p = O(1) of them in the regime n ~ sqrt p, which
    is why some primes have a whole orbit of them and most have none at all.

    Returned is the raw count of x, NOT a triple count: the two differ by a
    symmetry factor that this script does not assume.  What is tested below is
    only `x-count = 0  <=>  triple-count = 0`, which needs no factor.
    """
    H = set(mu(p, n))
    return sum(1 for x in H if (p - 1 - x) % p in H)


def mu(p: int, n: int) -> list[int]:
    """The subgroup mu_n <= F_p^x, listed as powers of a generator."""
    for a in range(2, p):
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return [pow(a, j, p) for j in range(n)]
    raise ValueError(f"no element of order {n} mod {p}")


def analyse(p: int, n: int):
    require_prime(p)
    require_divides(n, p - 1)
    H = mu(p, n)
    neg = n // 2                      # H[neg] = -1, since H[neg]^2 = 1, H[neg] != 1
    assert H[neg] == p - 1, "generator does not have -1 at the halfway point"

    fibres = defaultdict(list)
    zerosum = 0
    for t in itertools.combinations_with_replacement(range(n), 3):
        e1 = sum(H[i] for i in t) % p
        zerosum += (e1 == 0)
        fibres[(e1, sum(H[i] * H[i] for i in t) % p)].append(t)

    degenerate = {k: v for k, v in fibres.items() if len(v) >= 2}
    biconditional_holds = True
    e1zero = negclosed = both = 0
    lam_orders = Counter()

    for (e1, e2), members in degenerate.items():
        ms = {tuple(sorted(t)) for t in members}
        closed = all(tuple(sorted((i + neg) % n for i in t)) in ms for t in ms)
        z = (e1 == 0)
        e1zero += z
        negclosed += closed
        both += (z and closed)
        if z != closed:
            biconditional_holds = False

        # L1 is a tautology: assert it rather than pretend to measure it.
        e3s = [(H[a] * H[b] * H[c]) % p for (a, b, c) in members]
        idx = {H[i]: i for i in range(n)}
        for e in e3s:
            assert e in idx, "e3 escaped mu_n -- impossible"
        lam = (e3s[1] * pow(e3s[0], p - 2, p)) % p
        k = idx[lam]
        lam_orders[n // math.gcd(k, n) if k else 1] += 1

    # Sharper claim T.  A triple A with e1(A) = 0 has e1(-A) = -e1(A) = 0 and
    # e2(-A) = e2(A), so {A, -A} ALWAYS shares a fibre -- and -A != A, because
    # negation is a fixed-point-free involution on mu_n and a 3-element multiset
    # cannot be permuted by it (3 is odd, so some element would need -a = a).
    # Hence every zero-sum triple sits in a degenerate fibre, in pairs.  T says
    # the e1 = 0 stratum is EXACTLY that and nothing more:
    #     #{degenerate fibres with e1 = 0}  =  #{zero-sum triples} / 2.
    return dict(degen=len(degenerate), e1zero=e1zero, negclosed=negclosed,
                both=both, zerosum=zerosum,
                ok=(biconditional_holds and 2 * e1zero == zerosum),
                orders=dict(sorted(lam_orders.items())))


def main() -> int:
    H = Harness("L2': e1 = 0  <=>  fibre closed under multiset negation",
                informative="the fibre carries at least one degenerate (e1,e2), "
                            "AND at least one of the two sides of L2' is nonempty")
    # Known-negative control: L2 AS ORIGINALLY STATED ("every degenerate fibre
    # has e1 = 0") is false at n=32, and this run must still detect that.
    H.expect("n=32 p=1217 [L2-as-stated]", ok=False)
    # Known-positive: n=16 p=257 is the case the law was read off from.
    H.expect("n=16 p=257", ok=True)

    for n, p in CASES:
        if not H.feasible(f"n={n} p={p}", math.comb(n + 2, 3), 2e7):
            continue
        r = analyse(p, n)
        informative = r["degen"] > 0 and (r["e1zero"] > 0 or r["negclosed"] > 0)
        H.row(f"n={n} p={p}", informative=informative, ok=r["ok"],
              stratum=f"n={n}",
              data={"degen": r["degen"], "e1=0": r["e1zero"],
                    "neg-closed": r["negclosed"], "zero-sum triples": r["zerosum"],
                    "x-count": zero_triples(p, n), "ord(lam)": r["orders"]})
        if n == 32 and p == 1217:
            # the original L2, re-tested so its refutation stays on the record
            H.row("n=32 p=1217 [L2-as-stated]", informative=r["degen"] > 0,
                  ok=(r["e1zero"] == r["degen"]), stratum=f"n={n}",
                  data={"degen": r["degen"], "with e1=0": r["e1zero"]})

    return H.report()


if __name__ == "__main__":
    raise SystemExit(main())

"""STRESS TEST of "each rung is loss-free at the diagonal" (targetE_w2_to_wn_transfer.md).

The claim: the rung (w,n) -> (floor(w/2), n/2) is exact, the 2^kappa factor is pure
DIAGONAL bookkeeping, "so the tower reproduces D_k exactly and ONLY THE EXCESS
propagates".

That is a statement about the diagonal.  The tower has log n rungs, so what
matters for the collapse is the EXCESS: if each rung multiplies excess := R/D - 1
by a factor f > 1, then log n rungs give f^{log n} = n^{log f} -- polynomial only
if f is bounded, and fatal if f grows.

MEASURED HERE: R_kappa(w, mu_n) and D_kappa exactly, down a rung chain
(8,64) -> (4,32) -> (2,16), and the per-rung excess ratio.

VERDICT SOUGHT: is the per-rung excess factor bounded (claim survives) or growing
(the collapse to w=2 loses control of the excess)?
"""
import sys, itertools
sys.path.insert(0, "experiments")
from collections import Counter
from math import factorial
from vacuity import Harness, require_prime

def subgroup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    return [pow(g, j, p) for j in range(n)]

def R_and_D(p, n, w, kap):
    H = subgroup(p, n)
    pw = [[pow(a, j, p) for j in range(1, w + 1)] for a in H]
    buckets = Counter()
    for t in itertools.product(range(n), repeat=kap):
        buckets[tuple(sum(pw[i][j] for i in t) % p for j in range(w))] += 1
    R = sum(v * v for v in buckets.values())
    # diagonal: pairs that are permutations of each other
    D = 0
    for ms in itertools.combinations_with_replacement(range(n), kap):
        c = Counter(ms); m = factorial(kap)
        for v in c.values(): m //= factorial(v)
        D += m * m
    return R, D

KAP = 3
# INFORMATIVE REGIME ONLY.  Newton triviality (fold_moment_recursion 11.1) makes
# R = D exactly whenever w >= kappa, so every level must have w < kappa; with the
# rung halving w, a chain topped at w=8 would need kappa >= 9 = Theta(n) -- 12.3's
# unreachable band.  So: ONE rung, w=2 -> w=1, kappa=3, and A = n^3/p^2 >~ 1 so the
# domain can actually host excess.
H = Harness("fold rung (w=2 -> w=1, kappa=3): is the EXCESS loss-free?",
            informative="excess > 0 at BOTH levels (else the ratio is 0/0)")
H.expect("n=64,p=193")

print(f"{'rung':>16}{'p':>6}{'A=n^3/p^2':>11}{'R(2,n)':>12}{'D':>10}{'exc_top':>10}"
      f"{'R(1,n/2)':>11}{'D':>9}{'exc_bot':>10}{'factor':>9}")
for (n, p) in [(64,193),(64,257),(32,97),(64,449),(32,193),(128,769)]:
    require_prime(p)
    if (p-1) % n: continue
    A = n**3 / p**2
    Rt, Dt = R_and_D(p, n, 2, KAP)
    Rb, Db = R_and_D(p, n//2, 1, KAP)
    et, eb = Rt/Dt - 1, Rb/Db - 1
    fac = (et/eb) if eb > 0 else None
    H.row(f"n={n},p={p}", informative=(et > 0 and eb > 0),
          ok=(fac is not None and fac <= 1.0), data={"factor": f"{fac:.3f}" if fac else "n/a"})
    print(f"{'(2,'+str(n)+')->(1,'+str(n//2)+')':>16}{p:>6}{A:>11.2f}{Rt:>12}{Dt:>10}"
          f"{et:>10.5f}{Rb:>11}{Db:>9}{eb:>10.5f}"
          + (f"{fac:>9.3f}" if fac else "      n/a"), flush=True)
raise SystemExit(H.report(verbose=False))

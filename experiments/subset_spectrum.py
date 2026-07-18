"""Full xi-spectrum-by-support sweep of the m-subset exponential sum Shat(xi).

Question (from the MCA-track exchange): is the fold axis the ONLY obstruction
to the uniform saving delta = max_{xi!=0} |Shat(xi)|/C(n,m) < 1?

Shat(xi) = sum_{M subset mu_n, |M|=m} psi(xi . p_{<=w}(M)),  p_j(M)=sum_{a in M} a^j.

Under the fold a -> -a: p_j -> (-1)^j p_j. So the fold-INVARIANT power sums are
the EVEN j, and a character xi is fold-invariant iff xi_j = 0 for all ODD j.
For w=2 that is exactly xi=(0,.). The hypothesis to test:

  delta is large ONLY on fold-invariant (even-supported) xi;
  off that subspace (some odd-j coordinate nonzero) delta is uniformly small.

If true, the uniform-saving lemma reduces to a single explicit character family.

Reports, per (n,m,w,regime):
  delta_all      = max over all xi != 0
  delta_fold     = max over xi supported on EVEN indices only (fold-invariant)
  delta_offfold  = max over xi with SOME odd-index coordinate nonzero
  and the full per-support-pattern table (support = set of nonzero coords).
"""
import itertools
import numpy as np
from math import comb


def setup(n):
    p = n + 1
    while not (all(p % d for d in range(2, int(p**0.5) + 1)) and (p - 1) % n == 0):
        p += 1
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def bigger_field(n, mult):
    p = n * mult + 1
    while not all(p % d for d in range(2, int(p**0.5) + 1)):
        p += n
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def run(n, m, w, p, MU, regime):
    subsets = list(itertools.combinations(MU, m))
    C = len(subsets)
    # power-sum matrix ps[M, j] = sum_{a in M} a^{j+1} mod p,  j=0..w-1
    ps = np.array([[sum(pow(a, j + 1, p) for a in M) % p for j in range(w)]
                   for M in subsets], dtype=np.int64)               # (C, w)
    # all nonzero xi in F_p^w
    XI = np.array([xi for xi in itertools.product(range(p), repeat=w)
                   if any(xi)], dtype=np.int64)                     # (Nxi, w)
    # Shat(xi) = sum_M exp(2pi i (ps . xi)/p); do it in chunks over xi
    roots = np.exp(2j * np.pi * np.arange(p) / p)                   # value of psi(k)
    deltas = np.empty(len(XI))
    CH = 2000
    for s in range(0, len(XI), CH):
        chunk = XI[s:s + CH]                                        # (c, w)
        phase = (ps @ chunk.T) % p                                 # (C, c)
        S = roots[phase].sum(axis=0)                               # (c,)
        deltas[s:s + CH] = np.abs(S) / C
    # classify each xi by support (nonzero coords) and by fold-parity
    odd_idx = [j for j in range(w) if (j + 1) % 2 == 1]            # coords for odd power sums
    supp = (XI != 0)                                               # (Nxi, w) bool
    has_odd = supp[:, odd_idx].any(axis=1) if odd_idx else np.zeros(len(XI), bool)
    fold = ~has_odd                                                # even-supported only
    delta_all = deltas.max()
    delta_fold = deltas[fold].max() if fold.any() else float('nan')
    delta_off = deltas[has_odd].max() if has_odd.any() else float('nan')
    A = C / p**w
    print(f"[{regime}] n={n} m={m} w={w} p={p} idx={(p-1)//n}  C={C}  A={A:.3g}")
    print(f"    delta_all     = {delta_all:.4f}")
    print(f"    delta_fold    = {delta_fold:.4f}   (xi supported on EVEN j only = fold-invariant)")
    print(f"    delta_offfold = {delta_off:.4f}   (xi with some ODD j nonzero)")
    verdict = ("FOLD IS THE OBSTRUCTION" if (not np.isnan(delta_off)
               and delta_fold - delta_off > 0.05) else
               "off-fold NOT smaller" if not np.isnan(delta_off) else "no odd coords (w=1)")
    print(f"    -> {verdict}")
    # per-support-pattern max delta (support = frozenset of nonzero coords, 1-indexed)
    from collections import defaultdict
    bysupp = defaultdict(float)
    keys = [tuple(j + 1 for j in range(w) if supp[i, j]) for i in range(len(XI))]
    for i, k in enumerate(keys):
        bysupp[k] = max(bysupp[k], deltas[i])
    rows = sorted(bysupp.items(), key=lambda kv: -kv[1])
    print("    per-support max delta (top): " +
          "  ".join(f"{k}:{v:.3f}" for k, v in rows[:6]))
    print(flush=True)


if __name__ == "__main__":
    print("=== large-mu_n regime (n > sqrt p) — prize scale ===")
    for n, m, w in [(10, 3, 2), (10, 3, 3), (10, 4, 3)]:
        p, MU = setup(n)
        run(n, m, w, p, MU, "large-mu")
    print("=== small subgroup regime (index ~2) ===")
    for n, m, w in [(8, 3, 2), (8, 3, 3), (8, 4, 3)]:
        p, MU = setup(n)
        run(n, m, w, p, MU, "subgroup")
    print("=== deep-annealed regime (n << sqrt p) — w=2 only (w=3 = p^3 chars too big) ===")
    for n, m, w in [(8, 3, 2)]:
        p, MU = bigger_field(8, 20)   # p ~ 160, keeps p^2 spectrum modest
        run(n, m, w, p, MU, "annealed")
    print("Hypothesis: delta_fold >> delta_offfold in every regime  <=>  the")
    print("fold-invariant (even-supported) characters are the ONLY obstruction to")
    print("delta < 1, so the uniform-saving lemma reduces to that one family.")

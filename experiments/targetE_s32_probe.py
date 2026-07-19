"""Probe s=32: is the small-norm separation real at the crossover?

idea3_exceptional_endgame.md Sec 6.2: the observed resonance norm sits at
obs/typical = 8.3 (s=16, ABOVE typical), 0.18 (s=32), 1.1e-8 (s=64).  So s=32 is
where separation should just be appearing, and it is the largest level where the
full family is enumerable.

FAMILY.  x = sum_3 zeta^a - sum_3 zeta^b in Z[zeta_32] = Z[t]/(t^16+1).  Reducing
zeta^{L+16} = -zeta^L, each of the six terms contributes +-e_j independently (the
a/b choice and the L >= 16 choice each flip a sign, and both are free).  So the
family is EXACTLY the integer vectors c in Z^16 with |c|_1 <= 6 and |c|_1 even --
no realizability check needed.

NORM.  |N(x)| = |det M| where M is the negacyclic circulant of c
(M[i][j] = c[i-j] for i>=j, -c[i-j+16] otherwise).  Computed in batches with
numpy; 16x16 integer dets with entries <= 6 are far inside float64 range.

QUESTION.  What fraction of the family has |N(x)| <= 295424, the norm actually
observed at the s=32 worst prime (p=577)?  At s=16 the analogous cut kept 58% --
no separation, so the enumerable-list premise had nothing to bite on.  If the
fraction here is small, separation is emerging on schedule; if it is again large,
the premise fails at s=32 too and "large s only" needs to mean much larger.
"""

from itertools import combinations

import numpy as np


def compositions(total, parts):
    """Ordered tuples of `parts` positive ints summing to `total`."""
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def family(dim, weight):
    """All c in Z^dim with |c|_1 == weight."""
    out = []
    for k in range(1, min(dim, weight) + 1):
        comps = list(compositions(weight, k))
        signs = [[1 if (m >> i) & 1 == 0 else -1 for i in range(k)]
                 for m in range(2 ** k)]
        for pos in combinations(range(dim), k):
            for comp in comps:
                for sg in signs:
                    c = [0] * dim
                    for idx, p in enumerate(pos):
                        c[p] = sg[idx] * comp[idx]
                    out.append(c)
    return np.array(out, dtype=np.int64)


def negacyclic_batch(C, half):
    """Stack of multiplication matrices, shape (n, half, half)."""
    n = C.shape[0]
    i = np.arange(half)[:, None]
    j = np.arange(half)[None, :]
    d = i - j
    idx = np.where(d >= 0, d, d + half)
    sign = np.where(d >= 0, 1, -1)
    return C[:, idx] * sign[None, :, :]


def norms(C, half, batch=40000):
    out = np.empty(C.shape[0])
    for a in range(0, C.shape[0], batch):
        M = negacyclic_batch(C[a:a + batch], half).astype(float)
        out[a:a + batch] = np.abs(np.linalg.det(M))
    return out


if __name__ == "__main__":
    s, half = 32, 16
    C = np.vstack([family(half, w) for w in (2, 4, 6)])
    print(f"s={s}: family size |c|_1 in {{2,4,6}} = {C.shape[0]}")
    N = norms(C, half)
    N = N[N > 0.5]
    print(f"    nonzero norms: {len(N)}")
    qs = [0.01, 0.10, 0.25, 0.50, 0.75, 0.90, 0.99]
    print("    norm quantiles: " +
          ", ".join(f"q{int(q*100)}={np.quantile(N, q):.3e}" for q in qs))
    print(f"    typical 6^{half//2} = {6.0**(half//2):.3e}   max 6^{half} = {6.0**half:.3e}")
    for H, tag in [(295424, "observed at p=577"), (6.0 ** 8, "typical"),
                   (1e4, "1e4"), (1e3, "1e3")]:
        frac = float((N <= H).mean())
        print(f"    fraction with |N| <= {H:.4g} ({tag}): {frac:.4f}")

#!/usr/bin/env python3
"""NS1005 section 7 -- does the (Theta1) margin grow or shrink with the conductor?

Harness only; nothing written to STATE.md or THE_SYNTHESIS.md.

s6 showed (Theta1) is one quadratic system: e_j(T_s) mod 8 is exactly degree 2 in the
section bits, so depth >= 3 needs

    (r1) 2 | e_j(V);   (r2) L_V(1_s) = alpha'  (affine, solution set a coset s0 + ker L_V);
    (r3) the quadratic residue map vanishes somewhere on that coset.

By the affine Ax-Katz/Warning count a quadratic system whose effective rank falls below about
dim/2 is FORCED to have solutions.  s6 measured rank 16 against threshold 12 on the rigid fold
at h = 32 -- one fold, one conductor.  THE QUESTION THIS ASKS: across many folds and three
conductors, does

    margin := dim(span of the rung-3 image)  -  dim(ker L_V)/2

stay positive, and does it GROW with h?  A shrinking margin would put (Theta1) in danger; a
growing one is the first quantitative evidence for it that is not a depth census.

The measured span is a LOWER bound on the true one (we sample the coset), so the test is
one-sided in the safe direction: a measured span above the threshold really is above it.

Runtime: ~15 minutes.  The prize is not proved.
"""

from itertools import combinations
import random

from ns1005b_global_max import esym, val, v2, mul, _mono
from ns1005d_quadratic_rung import rank_f2, solve_f2, kernel_basis, vec_mod


def beta_cols(V, j, h):
    out = []
    for v in V:
        Ev = esym([x for x in V if x != v], h)
        out.append(mul(Ev[j - 1], _mono(v, h), h))
    return out


def probe(V, j, h, nsamp, rng):
    """Return (status, dim_ker, span_dim, zero_found) for one (fold, layer)."""
    alpha = esym(V, h)[j]
    if any(x % 2 for x in alpha):
        return ("r1-fails", 0, 0, False)
    cols = beta_cols(V, j, h)
    alpha_p = [(x // 2) % 2 for x in alpha]
    s0 = solve_f2(cols, alpha_p, h)
    if s0 is None:
        return ("no-depth-2", 0, 0, False)
    ker = kernel_basis(cols, h)
    d = len(ker)
    if d == 0:
        return ("kernel-trivial", 0, 0, False)
    idx = list(V)
    vals = []
    zero = False
    N = 1 << d
    masks = range(N) if d <= 13 else [rng.randrange(N) for _ in range(nsamp)]
    for mask in masks:
        bits = s0
        for i in range(d):
            if mask >> i & 1:
                bits ^= ker[i]
        s = {idx[i] for i in range(len(idx)) if bits >> i & 1}
        e = esym([v + (h if v in s else 0) for v in V], h)[j]
        m8 = vec_mod(e, 8)
        if any(x % 4 for x in m8):
            return ("r2-broken", d, 0, False)      # should not happen
        q = [(x // 4) % 2 for x in m8]
        if not any(q):
            zero = True
        vals.append(q)
    span, _, _ = rank_f2(vals, h)
    return ("ok", d, span, zero)


def main():
    rng = random.Random(31)
    print("margin := dim(span of the rung-3 image) - dim(ker L_V)/2")
    print("Ax-Katz forces a depth-3 solution when the margin goes NEGATIVE.")
    print()
    print("  h   fold                     j   dim ker   span   thresh   margin  0 in image")
    print("  " + "-" * 74)

    for h in (16, 32, 64):
        folds = [("rigid [0,h)\\{0,h/2}", [s for s in range(h) if s not in (0, h // 2)])]
        # a few two-point folds with 16 | d (s69 says these are where depth 2 lives)
        for c in (1, 2):
            W = (0, 16 * c % h)
            if W[0] != W[1]:
                folds.append(("minus {%d,%d}" % W, [s for s in range(h) if s not in W]))
        # random medium folds
        for _ in range(2):
            k = rng.randrange(max(3, h // 2), h)
            V = sorted(rng.sample(range(h), k))
            folds.append(("random |V|=%d" % k, V))

        for name, V in folds:
            layers = [len(V) // 2 - 1, len(V) // 2]
            for j in layers:
                if not (2 <= j < len(V)):
                    continue
                st, d, span, zero = probe(V, j, h, 1 << 12, rng)
                if st != "ok":
                    print("  %3d %-24s %3d   %s" % (h, name, j, st))
                    continue
                thr = d / 2
                print("  %3d %-24s %3d   %5d   %5d   %6.1f   %+6.1f   %s"
                      % (h, name, j, d, span, thr, span - thr,
                         "YES -- (Theta1) REFUTED" if zero else "no"))
        print()

    print("Reading: every margin positive means (Theta1) is nowhere near the Ax-Katz")
    print("threshold on the families tested. The prize is not proved. Nothing banked.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""NS1005 section 8 -- the sampling control for section 7's declining ratio.

Harness only; nothing written to STATE.md or THE_SYNTHESIS.md.

s7 measured the rung-3 image span on the coset s0 + ker L_V and found the ratio
span/dim(ker) declining, 0.667 at h = 32 (dim 24, span 16) to 0.558 at h = 64
(dim 52, span 29), both from 2^12 samples.  s7 flagged the obvious worry:

    the span is a LOWER bound, so a larger coset sampled at a fixed budget will
    look lower-dimensional whether or not it really is.

THIS IS THAT CONTROL.  Measure the span at a ladder of sample sizes and see whether it
SATURATES.  If span(2^k) climbs with k and has not levelled off at 2^12, the decline in
s7 is an artifact of the fixed budget and the ratio says nothing.  If it saturates well
before 2^12 at both conductors, the decline is real and is the one number pointing
against (Theta1).

At h = 32 the coset has 2^24 points, so 2^12 is 0.02% of it; at h = 64 it has 2^52, so
2^12 is 10^-13 of it.  That asymmetry alone is reason to suspect the artifact -- but a
span can saturate long before the sample exhausts the space, which is exactly what a
saturation ladder detects.

Runtime: ~20 minutes.  The prize is not proved.
"""

import random

from ns1005b_global_max import esym, mul, _mono
from ns1005d_quadratic_rung import rank_f2, solve_f2, kernel_basis, vec_mod


def setup(V, j, h):
    """Return (s0, ker, idx) for the depth-2 coset, or None if there is none."""
    alpha = esym(V, h)[j]
    if any(x % 2 for x in alpha):
        return None
    cols = []
    for v in V:
        Ev = esym([x for x in V if x != v], h)
        cols.append(mul(Ev[j - 1], _mono(v, h), h))
    s0 = solve_f2(cols, [(x // 2) % 2 for x in alpha], h)
    if s0 is None:
        return None
    return s0, kernel_basis(cols, h), list(V)


def residues(V, j, h, s0, ker, idx, n):
    """n rung-3 residues from random points of the coset."""
    d = len(ker)
    out = []
    for _ in range(n):
        bits = s0
        m = random.randrange(1 << d)
        for i in range(d):
            if m >> i & 1:
                bits ^= ker[i]
        s = {idx[i] for i in range(len(idx)) if bits >> i & 1}
        e = esym([v + (h if v in s else 0) for v in V], h)[j]
        m8 = vec_mod(e, 8)
        out.append([(x // 4) % 2 for x in m8])
    return out


def main():
    print("SATURATION LADDER: does the measured rung-3 span level off, or keep climbing?")
    print("If it has not levelled off by the largest budget, s7's declining ratio is an artifact.")
    print()
    for h in (32, 64):
        V = [s for s in range(h) if s not in (0, h // 2)]
        j = h // 2 - 1
        st = setup(V, j, h)
        if st is None:
            print("  h=%3d : no depth-2 coset on the rigid fold" % h)
            continue
        s0, ker, idx = st
        d = len(ker)
        print("  h=%3d  rigid fold, j=%d, dim ker = %d  (coset has 2^%d points)" % (h, j, d, d))
        random.seed(101)
        pool = []
        prev = None
        for k in (6, 8, 10, 12, 13, 14):
            need = (1 << k) - len(pool)
            if need > 0:
                pool += residues(V, j, h, s0, ker, idx, need)
            span, _, _ = rank_f2(pool, h)
            zero = any(not any(q) for q in pool)
            flag = ""
            if prev is not None:
                flag = "  (+%d since previous)" % (span - prev)
            prev = span
            print("        samples 2^%-2d : span %3d   ratio %.3f   0 in image: %s%s"
                  % (k, span, span / d, "YES" if zero else "no", flag))
        print()

    print("Reading: a span still climbing at 2^14 means the s7 ratio compares two")
    print("under-measured numbers and cannot be read as a trend.")
    print("The prize is not proved. Nothing banked.")


if __name__ == "__main__":
    main()

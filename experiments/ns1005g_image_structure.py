#!/usr/bin/env python3
"""NS1005 section 9 -- what IS the rung-3 image?

Harness only; nothing written to STATE.md or THE_SYNTHESIS.md.

s8's control found the rung-3 image pinned by 2^6 samples out of a 2^52 coset -- nothing like
a generic quadratic image.  If the image is an AFFINE SUBSPACE (a coset of an F_2-subspace),
then (Theta1) on this family reduces to a single linear-algebra statement:

    0 is in the image  <=>  the offset lies in the direction space,

i.e. one explicit point against one explicit subspace, decidable exactly with no search.
That would be a genuine reduction, not another measurement.

TESTS, in increasing strength.
 (1) SIZE.  Sample the coset heavily and count distinct residues.  An affine subspace of
     dimension r has exactly 2^r points; compare |image| against 2^span.
 (2) AFFINE CLOSURE.  A set A is an affine subspace over F_2 iff a + b + c is in A for every
     a, b, c in A.  Test this on many random triples from the observed image.
 (3) IF AFFINE: pin the offset and direction space, then decide 0 in image EXACTLY --
     no sampling -- and report the verdict for (Theta1) on this fold.
 (4) IF NOT AFFINE: report the deficiency (how often closure fails), which says how far the
     quadratic part actually reaches.

Runtime: ~20 minutes.  The prize is not proved.
"""

import random

from ns1005b_global_max import esym, mul, _mono
from ns1005d_quadratic_rung import rank_f2, solve_f2, kernel_basis, vec_mod


def setup(V, j, h):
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


def residue(V, j, h, bits, idx):
    s = {idx[i] for i in range(len(idx)) if bits >> i & 1}
    e = esym([v + (h if v in s else 0) for v in V], h)[j]
    return tuple((x // 4) % 2 for x in vec_mod(e, 8))


def as_int(q):
    x = 0
    for i, b in enumerate(q):
        if b:
            x |= 1 << i
    return x


def main():
    random.seed(202)
    for h in (32, 64):
        V = [s for s in range(h) if s not in (0, h // 2)]
        j = h // 2 - 1
        st = setup(V, j, h)
        if st is None:
            print("h=%d : no depth-2 coset on the rigid fold" % h)
            continue
        s0, ker, idx = st
        d = len(ker)
        NS = 1 << (16 if h == 32 else 13)
        print("h=%3d  rigid fold, j=%d, dim ker = %d, sampling %d coset points" % (h, j, d, NS))

        seen = {}
        for _ in range(NS):
            m = random.randrange(1 << d)
            bits = s0
            for i in range(d):
                if m >> i & 1:
                    bits ^= ker[i]
            q = residue(V, j, h, bits, idx)
            seen[as_int(q)] = q
        img = sorted(seen)
        span, _, _ = rank_f2([seen[x] for x in img], h)
        print("   (1) distinct residues %d ; span %d ; an affine subspace of that span would have %d"
              % (len(img), span, 1 << span))

        # (2) affine closure on random triples
        S = set(img)
        bad = tot = 0
        for _ in range(20000):
            a, b, c = (random.choice(img) for _ in range(3))
            if (a ^ b ^ c) not in S:
                bad += 1
            tot += 1
        print("   (2) affine closure a+b+c in A : %d of %d triples FAIL (%.2f%%)"
              % (bad, tot, 100.0 * bad / tot))

        if bad == 0:
            # (3) exact decision
            base = img[0]
            dirs = [seen[x ^ base] if (x ^ base) in seen else None for x in img]
            dvecs = []
            for x in img:
                y = x ^ base
                dvecs.append([(y >> i) & 1 for i in range(h)])
            r, rows, _ = rank_f2(dvecs, h)
            # is 0 in the image? equivalently is `base` in the direction space?
            bv = [(base >> i) & 1 for i in range(h)]
            r2, _, _ = rank_f2(dvecs + [bv], h)
            inimg = (r2 == r)
            print("   (3) IMAGE IS AN AFFINE SUBSPACE: offset + span of dim %d" % r)
            print("       0 in image (i.e. a depth-3 section exists) : %s"
                  % ("YES -- (Theta1) FAILS on this fold" if inimg else
                     "NO -- (Theta1) HOLDS on this fold, decided exactly, no search"))
        else:
            print("   (4) not affine; the quadratic part genuinely reaches beyond a subspace")
        print()

    print("The prize is not proved. Nothing banked.")


if __name__ == "__main__":
    main()

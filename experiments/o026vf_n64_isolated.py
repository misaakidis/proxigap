#!/usr/bin/env python3
"""
o026vf — isolated zeros of e_15 on 30-subsets of mu_64, by parity slice, and their growth from conductor 32 (round note §199;
computation by lane T; representatives and engines in notes/o026_scripts/n64slices_20261021/).

Runtime: about 5 s (exact checks of the 95 committed orbit representatives in Z[zeta_64]).  The enumeration (n64slice.c, 6.8*10^11
pairs at two primes for the slice |T_o| = 5, 5361 s on 4 processes) and the six-point subtorus tests (subtorus6.c) are lane T's scratch
runs, committed.

Setting.  The monomial line whose condition is e_15(T) = 0 on 30-subsets of mu_64 (the conductor-64 analogue of the e_7 line of round
note §191(c)); slices by the size s = |T_o| of the odd-exponent class; orbits under the parity-preserving affine half {k -> u k + b,
u odd, b even}.

Claims [T].
(1) Slice s = 3: 43 330 560 zero sets, all coset-padded (a mu_16-coset plus free points); no isolated zero.
(2) Slice s = 4: 579 630 336 zero sets; besides the coset-padded ones, 3027 orbits, of which, at the six-point subtorus bound (the bound used
    at N = 32), 7 are isolated: 4 with trivial stabiliser and exactly 5 nonzero parity-descent terms (3, 2), and 3 with stabiliser
    {k -> 33k} (an antipodally closed odd class) and 3 terms (3, 0).
(3) Slice s = 5: 4 607 482 880 coset-padded sets plus 398 orbits; at the six-point bound 43 orbits are isolated, all with trivial
    stabiliser and 6 nonzero descent terms (3, 3).  The new six-point ties are two antipodal pairs moving by y and 1/y, the mirror tie one
    fold down (it needs e_13(C) = 0 and e_15(C) + a^2 b^2 e_11(C) = 0 on the core).
(4) Like-for-like growth of isolated orbits with trivial stabiliser, N = 32 -> 64: s = 3: 0 -> 0; s = 4: 1 -> 4; s = 5: 10 -> 43.  Lane T's
    conjecture [C] holds in every trivial-stabiliser case: an isolated zero with trivial stabiliser has at least five nonzero
    parity-descent terms.
Asserted here exactly: every representative is a 30-set in its slice with e_15 = 0 in Z[zeta_64]; for the isolated ones, the stabiliser in
the parity-preserving affine half and the descent-term counts are as stated, and the counts are 4 + 3 at s = 4 and 43 at s = 5.

The prize is not proved.
"""
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'n64slices_20261021', 'n64_orbit_reps.txt')


def esyms(A, N):
    r = np.zeros((len(A) + 1, N), dtype=object)
    r[0, 0] = 1
    for a in A:
        r[1:] = r[1:] + np.roll(r[:-1], a, axis=1)
    return r[:, : N // 2] - r[:, N // 2:]


def stabiliser(A, N):
    S = frozenset(A)
    return [(u, b) for u in range(1, N, 2) for b in range(0, N, 2) if frozenset((u * a + b) % N for a in A) == S]


def descent_terms(A, N, j):
    Te = sorted(a // 2 for a in A if a % 2 == 0)
    To = sorted((a - 1) // 2 for a in A if a % 2 == 1)
    Ee, Eo = esyms(Te, N // 2), esyms(To, N // 2)
    nz = lambda E, i: 0 <= i < len(E) and any(E[i])
    # lane T's convention: index the terms e_{j-i}(T_e) e_i(T_o) by the degree i in the odd class; A = i even, B = i odd
    A_ = sum(1 for i in range(0, j + 1, 2) if nz(Eo, i) and nz(Ee, j - i))
    B_ = sum(1 for i in range(1, j + 1, 2) if nz(Eo, i) and nz(Ee, j - i))
    return A_, B_


def main():
    N, j = 64, 15
    iso = {}
    n = 0
    for line in open(F):
        if line.startswith('#') or not line.strip():
            continue
        s = int(re.search(r's=(\d+)', line).group(1))
        A = list(map(int, line.split('T:')[1].split()))
        assert len(A) == 30 and sum(1 for a in A if a % 2) == s
        assert not any(esyms(A, N)[j]), A
        n += 1
        if 'sub6=isolated' in line:
            stab = stabiliser(A, N)
            d = descent_terms(A, N, j)
            dm = re.search(r'descent=(\d+),(\d+)', line)
            assert d == (int(dm.group(1)), int(dm.group(2))), (d, line[:60])
            kind = 'trivial' if stab == [(1, 0)] else ('x33' if sorted(stab) == [(1, 0), (33, 0)] else str(stab))
            iso.setdefault((s, kind, d), 0)
            iso[(s, kind, d)] += 1
    assert n == 95, n
    assert iso == {(4, 'trivial', (3, 2)): 4, (4, 'x33', (3, 0)): 3, (5, 'trivial', (3, 3)): 43}, iso
    for (s, kind, d), k in sorted(iso.items()):
        print("slice s=%d: %d isolated orbits, stabiliser %s, descent terms %s" % (s, k, kind, d))
    print("all %d representatives: e_15 = 0 exactly in Z[zeta_64]" % n)
    print("growth of trivial-stabiliser isolated orbits N=32 -> 64: s=4: 1 -> 4, s=5: 10 -> 43")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()

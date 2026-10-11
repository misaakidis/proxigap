"""o026kv -- the certificate as an imaginary part and the square class at level 64: the harmonic halves of the Pell coordinates are complex
conjugates, the certificate is 2i times the imaginary part of their product, the square class is "the product is real to one turn",
and exhaustively at level 64 (lift 0) the square class is three families with a closed-form rule; level-128 rows; one negative
(mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M2).

Conventions of o026gi / o026ks.  Q1, Q2 = Cyc's Pell coordinates (odd exponents), Q~2 = Q2 + (N - 1) Q1, sigma = zeta -> zeta^(1+n/2),
kappa = complex conjugation zeta -> zeta^-1, Q^(r) = the part of Q with exponents = r mod 4, w = v(Q1) + v(Q~2), tie offset = w - 4N - E_min,
excT = v(G) - n - w (excess over the tie); square class <=> excT >= n - 4 (sections 65, 66, 71).

Claims.
  (1) [P] Harmonic halves.  Q is real (a polynomial in the eta's), and kappa sends an exponent = 1 mod 4 to one = 3 mod 4, so
          Q^(3) = kappa Q^(1);  sigma acts by i on Q^(1) and by -i on Q^(3), so Q^(1) = (Q - i sigma Q)/2, the rotation-weight-1 (mod 4)
          projection of Q along the rotation pencil.  Hence, exactly, with Pi = Q1^(1) Q~2^(1),
              G = 2i (Pi - kappa Pi),     G- := Q~2 sigma(Q1) - sigma(Q~2) Q1 = 2i (Q~2^(3) Q1^(1) - Q~2^(1) Q1^(3)):
          the certificate is -4 Im(Pi), the anti-certificate the cross term.  Checked exactly at levels 64 and 128.
  (2) [P] / [T] Depths.  v(Q^(1)) = v(Q) - 2 (the two halves tie and cancel by one fold-plane digit), so v(Pi) = w - 4 and
              excT = v(Pi - kappa Pi) - v(Pi) - 4,    square class  <=>  v(Pi - kappa Pi) >= v(Pi) + n:
          the square class is "Pi is real to one turn", the ramified class "Pi is real to less than one turn", read through complex
          conjugation instead of sigma (the same split: it is an identity).  Checked on every named row.
  (3) [T] Exhaustively at level 64, lift 0 (scratch census64.py, all 11,440 seven-class sets, about 20 min on 4 processes): the square class
          has 388 members, in three families, each at the minimal tie offset of its family:
          (a) two quarter-turn pairs, no octagon (3840 sets): square <=> tie offset -28 = -(n/2 - 4) and v2(offset of the two pairs) = 3
              (256 sets, excT 68 or 76); at tie offset -28 with v2 = 2 every set (512) sits at excT = 52 = n - 12, the top of the ramified range;
          (b) an octagon {c0, c0 + 16, c0 + 32, c0 + 48} (two pairs, 640 sets): square <=> tie offset 4, the other three points in the three other
              residues c0 + 4, c0 + 8, c0 + 12 mod 16, and the one at c0 + 8 + 16b with b even, i.e. eight clicks after the quarter-turn pair
              whose orientation bit (top bit of k + k' + 2, section 125) is 0 (128 sets; excT 60 or 68 by the parity of the c0 + 12 point and
              the octagon's class mod 8); b odd gives excT 44;
          (c) three pairs with an octagon: the four orbit sets at tie offset 28 (excT 68, 68, 76, 84).
          Named rows re-checked here.
  (4) [T] Level 128 (scratch oct128.py: 300 octagon sets and 300 two-pair sets without octagon, random lifts): the square class occurs in
          both families (4 and 2 of 300); the no-octagon square rows have tie offset -60 = -(n/2 - 4); at that offset, pairs offset by
          v2 = 2 sit exactly at excT = n - 12 = 116 (7 of 7), as at level 64; the largest excT seen is 140 = n + 12 (octagon, floor excess
          144 = n + 16) [X] (review, M20: superseded by o026la claim 4, 148 = n + 20).  Named rows re-checked here.
  (5) [T] Negative: the square class is not torsion approximation.  For [1, 5, 9, 17, 25, 49, 57] (square, excT 68) each harmonic ratio
          Q^(3)/Q^(1) is only 24 ticks from the nearest root of unity of its coset, while their product is 72 ticks from 1.
Runtime: [X] about 20 s -> about 1 s (review, M20).  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy  # noqa: E402
from o026ks_hole_fold_plane import pell, tau  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def kappa(C, a):
    n, r = C.n, [0] * C.n
    for e, c in enumerate(a):
        if c:
            f = (-e) % (2 * n)
            if f < n:
                r[f] += c
            else:
                r[f - n] -= c
    return r


def half(Q, r):
    return [c if e % 4 == r else 0 for e, c in enumerate(Q)]


def data(C, ks):
    n, N = C.n, len(ks)
    q1, q2 = pell(C, ks)
    qt2 = C.add(q2, C.scal(N - 1, q1))
    G = C.G(ks)
    E1, E2 = half(q1, 1), half(qt2, 1)
    assert half(q1, 3) == kappa(C, E1) and half(qt2, 3) == kappa(C, E2), ("claim 1 conjugate halves", ks)
    I = C.mono(n // 2)
    assert C.sub(q1, C.mul(I, tau(C, q1))) == C.scal(2, E1), ("claim 1 projection", ks)
    Pi = C.mul(E1, E2)
    two_i = C.scal(2, I)
    assert G == C.mul(two_i, C.sub(Pi, kappa(C, Pi))), ("claim 1 G", ks)
    Gm = C.sub(C.mul(qt2, tau(C, q1)), C.mul(tau(C, qt2), q1))
    assert Gm == C.mul(two_i, C.sub(C.mul(half(qt2, 3), E1), C.mul(E2, half(q1, 3)))), ("claim 1 G-", ks)
    w = C.val(q1) + C.val(qt2)
    assert C.val(E1) == C.val(q1) - 2 and C.val(E2) == C.val(qt2) - 2 and C.val(Pi) == w - 4, ("claim 2", ks)
    excT = C.val(G) - n - w
    rel = C.val(C.sub(Pi, kappa(C, Pi))) - C.val(Pi)
    assert excT == rel - 4 and ((excT >= n - 4) == (rel >= n)), ("claim 2 excT", ks)
    E = min(energy(S, n) for S in itertools.combinations(ks, 5))
    return w - 4 * N - E, excT


def pair_offset(ks, n):
    cs = [k % n for k in ks]
    prs = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2]
    return [v2((p[0] - q[0]) % (n // 2)) for p, q in itertools.combinations(prs, 2)]


def octagon_rule(cs, n=64):
    """for an octagon class set with the other three points in three distinct residues mod 16: (square?, c parity)."""
    c0 = min(c for c in cs if all((c + (n // 4) * j) % n in cs for j in range(4)))
    octo = {(c0 + (n // 4) * j) % n for j in range(4)}
    m = {((r - c0) % 16): ((r - c0) % n) // 16 for r in cs if r not in octo}
    assert sorted(m) == [4, 8, 12]
    return m[8] % 2 == 0, m[12] % 2, c0 % 8


if __name__ == "__main__":
    t0 = time.time()
    C64, C128 = Cyc(64), Cyc(128)
    # (1), (2) and (3): named rows at level 64, lift 0
    rows64 = (([1, 5, 9, 17, 25, 49, 57], -28, 68), ([1, 5, 13, 21, 29, 37, 45], -28, 76), ([1, 5, 9, 17, 33, 37, 53], -28, 52),
              ([1, 5, 9, 17, 29, 33, 49], 4, 68), ([1, 5, 9, 17, 33, 45, 49], 4, 60), ([1, 5, 9, 13, 25, 41, 57], 4, 44),
              ([1, 5, 9, 17, 25, 33, 49], 4, 28), ([5, 9, 21, 29, 37, 41, 53], 28, 84), ([1, 17, 21, 25, 33, 49, 53], 28, 68))
    for ks, off, ex in rows64:
        assert data(C64, ks) == (off, ex), (ks, data(C64, ks))
    assert pair_offset([1, 5, 9, 17, 25, 49, 57], 64) == [3] and pair_offset([1, 5, 13, 21, 29, 37, 45], 64) == [3]
    assert pair_offset([1, 5, 9, 17, 33, 37, 53], 64) == [2]
    assert octagon_rule([1, 5, 9, 17, 29, 33, 49]) == (True, 1, 1) and octagon_rule([1, 5, 9, 17, 33, 45, 49]) == (True, 0, 1)
    assert octagon_rule([1, 5, 9, 13, 25, 41, 57])[0] is False
    print(f"(1)-(3) G = 2i(Pi - kappa Pi), halves conjugate, v(Pi) = w - 4, excT = v(Pi - kappa Pi) - v(Pi) - 4; level-64 family rows "
          f"(-28: v2 3 -> 68/76, v2 2 -> 52; octagon b even -> 60/68, b odd -> 44; orbit 84) [{time.time() - t0:.0f} s]")
    # (4) level 128
    rows128 = (([41, 233, 73, 193, 129, 117, 225], -60, 132), ([73, 157, 137, 89, 57, 249, 233], -60, 124),
               ([85, 153, 45, 117, 249, 21, 217], -60, 116), ([117, 21, 53, 85, 81, 229, 137], 4, 140))
    for ks, off, ex in rows128:
        assert data(C128, ks) == (off, ex), (ks, data(C128, ks))
    assert pair_offset([85, 153, 45, 117, 249, 21, 217], 128) == [2]
    print(f"(4) level 128: no-octagon square rows at offset -60 (132, 124), v2 = 2 at n - 12 = 116, octagon at 140 = n + 12 [{time.time() - t0:.0f} s]")
    # (5) torsion approximation fails
    ks = [1, 5, 9, 17, 25, 49, 57]
    q1, q2 = pell(C64, ks)
    qt2 = C64.add(q2, C64.scal(6, q1))
    for Q in (q1, qt2):
        a1, a3 = half(Q, 1), half(Q, 3)
        best = max(C64.val(C64.sub(a3, C64.mul(C64.mono(b), a1))) for b in range(2, 128, 4)) - C64.val(a1)
        assert best == 24, best
    print(f"(5) square row [1, 5, 9, 17, 25, 49, 57]: each harmonic ratio 24 ticks from torsion, the product 72 from 1 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

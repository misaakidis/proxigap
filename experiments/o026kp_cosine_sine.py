"""o026kp -- cosine, sine and the polygon under the 2-adic DFT: the Pell side reads the polygon's characteristic polynomial at the diagonals
of the square, the sines are the Galois image of the cosines (so they carry no accident of their own), and the turn in the floor is the
sine-cosine (Hilbert) defect: the certificate is the first-order derivative of a cosine-only pairing (framework note section 153).

Conventions of o026gi: x = zeta^k, zeta = zeta_2n, chiral k = 1 mod 4, cosine alphabet eta = x + 1/x, sine alphabet i xi = i(x - 1/x),
q = Pell coordinates (q1, q2) of an alphabet, G = B(q(eta), q(i xi)) with B(q, p) = q2 p1 + p2 q1 + 2(N - 1) q1 p1.

Claims.
  (1) [P] The polygon at the diagonals.  With J = zeta_8 + zeta_8^-1 = sqrt2, J - eta = -x^-1 (x - zeta_8)(x - zeta_8^-1) and
          J - i xi = -i x^-1 (x - zeta_8^7)(x - zeta_8^5): the Pell product of the cosine alphabet is the polygon's characteristic polynomial
          f(z) = prod (z - x_j) read at the diagonal pair {zeta_8, zeta_8^7} (and {zeta_8^3, zeta_8^5} for J = -sqrt2), the sine alphabet the
          same read through the quarter-turned pairing.  Antipodal diagonals are one turn apart (v(2 zeta_8) = n), which is eta - xi = 2/x.
  (2) [P] Chords: eta_i - eta_j = (x_i - x_j)(1 - x_i^-1 x_j^-1) and xi_i - xi_j = (x_i - x_j)(1 + x_i^-1 x_j^-1): one difference factor (the
          polygon's own DFT minor) and a sum factor of depth 2 in both alphabets for chiral points.
  (3) [P] The sines are the Galois image of the cosines.  sigma = sigma_(1 + n/2) fixes i and acts on chiral points as the quarter turn, so
          sigma(eta_j) = i xi_j, the sine Pell coordinates are p = sigma(q), G = B(q, sigma q), sigma(G) = -G, and the committee sums obey
          sigma(sum_S Vand(eta_S)) = -sum_S Vand(xi_S): the cosine and sine skeletons are equal at every level (checked exhaustively on the
          715 Galois representatives at level 64 in the scratch run cossin_sk.py, and on 30 class sets at 128).
  (4) [T] The turn is the Hilbert defect.  Replacing the sine alphabet i xi by i eta (equal below one turn, the difference -2i/x has depth n)
          gives the cosine-only pairing G_c = B(q(eta), q(i eta)), the cosine alphabet read at the holes J^2 = 2 and J^2 = -2; G_c is a full turn
          deeper than G on generic configurations (exactly n, at levels 64 and 128) and slightly less on deep seeds (52 and 56 at 64), and with dual
          numbers G = G_c + L + O(delta^2), L = sum_j delta_j dG/ds_j at s = i eta, delta_j = -2i/x_j, with v(L) = v(G) on 11/11 and the
          remainder 40 to 120 ticks deeper (scratch run hilbert.py).  So H = G/2 = -i sum_j x_j^-1 d/ds_j B(q(eta), q(s))|_{s = i eta} to leading
          order: the reduced certificate is a derivative of a cosine-only object along the conjugate points.
  (5) [P] / [T] The fold plane is where this happens (addendum to section 153).  sigma = sigma_(1 + n/2) is also the involution of the fold
          plane of section 47 (zeta_n -> -zeta_n), so with q~2 = q2 + (N - 1) q1 exactly G = q1 sigma(q~2) + q~2 sigma(q1) = 2 <q1, q~2>: the
          certificate is the fold-plane inner product of the cosine Pell data with its own Galois twin.  Split excess = (v(G) - n - w) + (w - 4N - E_min),
          w = v(q1) + v(q~2): on all 715 representatives at level 64 (lift 0) plus all 128 lifts of the 55 octagon representatives (scratch run
          foldplane64.py) the tie offset w - 4N - E_min lies in [-28, 32] and the excess over the tie is at most 84 = n + 20; it exceeds one turn,
          which by Hensel (section 49) forces the square class, on 560 configurations: 512 two-pair and 32 three-pair octagon configurations and
          16 two-pair class sets without an octagon (excess 40 and 48).  Named rows re-checked.
Runtime: about 3 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import galois  # noqa: E402
from o026kj_rotation_pencil import energy  # noqa: E402


def dual_ops(C):
    Z = [0] * C.n
    dm = lambda x, y: (C.mul(x[0], y[0]), C.add(C.mul(x[0], y[1]), C.mul(x[1], y[0])))
    da = lambda x, y: (C.add(x[0], y[0]), C.add(x[1], y[1]))
    ds = lambda x, y: (C.sub(x[0], y[0]), C.sub(x[1], y[1]))
    dsc = lambda c, x: (C.scal(c, x[0]), C.scal(c, x[1]))

    def qs(vs):
        a, b = (Z, Z), (C.mono(0), Z)
        for v in vs:
            a, b = ds(b, dm(v, a)), ds(dsc(2, a), dm(v, b))
        e = [(C.mono(0), Z), (Z, Z), (Z, Z), (Z, Z)]
        for v in vs:
            for r in range(3, 0, -1):
                e[r] = da(e[r], dm(v, e[r - 1]))
        return da(dm(e[1], a), b), da(dm(e[3], a), dm(e[2], b))

    def cert(q, p, N):
        (q1, q2), (p1, p2) = q, p
        return da(da(dm(q2, p1), dm(p2, q1)), dsc(2 * (N - 1), dm(q1, p1)))
    return Z, qs, cert


def committee_sum(C, alpha):
    s = [0] * C.n
    for S in itertools.combinations(range(len(alpha)), 5):
        r = C.mono(0)
        for i, j in itertools.combinations(S, 2):
            r = C.mul(r, C.sub(alpha[i], alpha[j]))
        s = C.add(s, r)
    return s


def hilbert_split(C, ks):
    """(v(G) - floor, v(L) - floor, v(G_c) - floor, v(G - G_c - L) - floor)."""
    n = C.n
    Z, qs, cert = dual_ops(C)
    I = C.mono(n // 2)
    X, Xi = [C.mono(k) for k in ks], [C.mono(-k) for k in ks]
    cos = [(C.add(a, b), Z) for a, b in zip(X, Xi)]
    sdual = [(C.mul(I, C.add(a, b)), C.scal(-2, C.mul(I, b))) for a, b in zip(X, Xi)]
    Gc, L = cert(qs(cos), qs(sdual), len(ks))
    G = C.G(ks)
    fl = 4 * len(ks) + n + min(energy(T, n) for T in itertools.combinations(ks, 5))
    R = C.sub(C.sub(G, Gc), L)
    return C.val(G) - fl, C.val(L) - fl, C.val(Gc) - fl, C.val(R) - fl


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    I = C.mono(n // 2)
    z8, z8i = C.mono(n // 4), C.mono(-n // 4)
    J = C.add(z8, z8i)
    assert C.mul(J, J) == C.scal(2, C.mono(0))
    for k in (1, 5, 37, 93, 121):
        x, xi_ = C.mono(k), C.mono(-k)
        eta, ixi = C.add(x, xi_), C.mul(I, C.sub(x, xi_))
        assert C.mul(C.sub(J, eta), C.scal(-1, x)) == C.mul(C.sub(x, z8), C.sub(x, z8i))
        assert C.mul(C.sub(J, ixi), C.scal(-1, x)) == C.mul(I, C.mul(C.sub(x, C.mono(7 * n // 4)), C.sub(x, C.mono(5 * n // 4))))
        assert C.val(C.sub(C.sub(x, xi_), eta)) is not None and C.sub(eta, C.sub(x, xi_)) == C.scal(2, xi_)
    assert C.val(C.scal(2, z8)) == n
    print(f"(1) J - eta = -x^-1 (x - zeta_8)(x - zeta_8^-1), J - i xi = -i x^-1 (x - zeta_8^7)(x - zeta_8^5); eta - xi = 2/x [{time.time() - t0:.0f} s]")
    for a, b in ((1, 13), (5, 117), (9, 41)):
        xa, xb, ia, ib = C.mono(a), C.mono(b), C.mono(-a), C.mono(-b)
        one = C.mono(0)
        assert C.sub(C.add(xa, ia), C.add(xb, ib)) == C.mul(C.sub(xa, xb), C.sub(one, C.mul(ia, ib)))
        assert C.sub(C.sub(xa, ia), C.sub(xb, ib)) == C.mul(C.sub(xa, xb), C.add(one, C.mul(ia, ib)))
        assert C.val(C.sub(one, C.mul(ia, ib))) == C.val(C.add(one, C.mul(ia, ib))) == 2
    print(f"(2) chords: one difference factor, sum factors 1 -+ (x_i x_j)^-1 of depth 2 [{time.time() - t0:.0f} s]")
    sig = 1 + n // 2
    for ks in ([1, 13, 41, 57, 85, 101, 117], [1, 33, 17, 49, 5, 9, 21], [1, 5, 9, 17, 33, 37, 49]):
        X, Xi = [C.mono(k) for k in ks], [C.mono(-k) for k in ks]
        eta = [C.add(a, b) for a, b in zip(X, Xi)]
        ixi = [C.mul(I, C.sub(a, b)) for a, b in zip(X, Xi)]
        xi = [C.sub(a, b) for a, b in zip(X, Xi)]
        assert [galois(C, e, sig) for e in eta] == ixi
        assert galois(C, I, sig) == I
        assert galois(C, committee_sum(C, eta), sig) == C.scal(-1, committee_sum(C, xi))
        G = C.G(ks)
        assert galois(C, G, sig) == C.scal(-1, G)
    print(f"(3) sigma_(1+n/2) sends eta to i xi, fixes i, negates G and maps the cosine committee sum to minus the sine one [{time.time() - t0:.0f} s]")
    rows = ((64, [1, 13, 41, 57, 85, 101, 117]), (64, [5, 9, 29, 45, 81, 93, 117]), (64, [1, 33, 17, 49, 5, 9, 21]), (128, [1, 13, 41, 57, 85, 101, 117]))
    for lvl, ks in rows:
        CC = C if lvl == 64 else Cyc(lvl)
        ex, vl, vc, vr = hilbert_split(CC, ks)
        assert vl == ex and vr > ex and vc > ex + lvl // 2, (lvl, ks, ex, vl, vc, vr)
        print(f"    level {lvl} {ks}: excess {ex}, v(L) - floor {vl}, v(G_c) - floor {vc} (= excess + {vc - ex}), remainder {vr}")
    from o026ij_gram_skeleton import galois as gal
    C64 = Cyc(64)

    def qs_plain(vs):
        a, b = [0] * 64, C64.mono(0)
        for v in vs:
            a, b = C64.sub(b, C64.mul(v, a)), C64.sub(C64.scal(2, a), C64.mul(v, b))
        e = [C64.mono(0), [0] * 64, [0] * 64, [0] * 64]
        for v in vs:
            for r in range(3, 0, -1):
                e[r] = C64.add(e[r], C64.mul(v, e[r - 1]))
        return C64.add(C64.mul(e[1], a), b), C64.add(C64.mul(e[3], a), C64.mul(e[2], b))

    for cs, L, tie_ex, off, ex in (([1, 5, 9, 25, 33, 49, 53], 0, 0, 0, 0), ([1, 5, 9, 25, 33, 41, 49], 0, 68, -28, 40),
                                   ([1, 5, 9, 17, 33, 37, 49], 77, 84, 28, 112), ([1, 5, 21, 25, 37, 49, 53], 0, 0, 32, 32)):
        ks = [c + 64 * ((L >> i) & 1) for i, c in enumerate(cs)]
        q1, q2 = qs_plain([C64.add(C64.mono(k), C64.mono(-k)) for k in ks])
        qt2 = C64.add(q2, C64.scal(6, q1))
        G = C64.G(ks)
        assert G == C64.add(C64.mul(q1, gal(C64, qt2, 33)), C64.mul(qt2, gal(C64, q1, 33)))
        w = C64.val(q1) + C64.val(qt2)
        E = min(energy(T, 64) for T in itertools.combinations(ks, 5))
        assert (C64.val(G) - 64 - w, w - 28 - E, C64.val(G) - 92 - E) == (tie_ex, off, ex), (cs, L)
    print(f"(5) G = q1 sigma(q~2) + q~2 sigma(q1) exactly; fold-plane split (excess over the tie, tie offset) on four named rows [{time.time() - t0:.0f} s]")
    print(f"(4) G = L + deeper: the first-order Hilbert term carries the certificate; the cosine-only pairing is about a turn deeper [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

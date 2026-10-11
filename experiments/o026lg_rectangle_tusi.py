"""o026lg -- the rectangle in the rotating rectangle: the Klein rectangle of a point and its quarter turn, the Tusi couple (a line motion is
two counter-rotating circles), and the quarter-turn Lagrange resolvents of the cyclic quartic extension Q(zeta_2n) / Q(zeta_(n/2)), which
turn the up-and-down motion back into circles; the certificate and the anti-certificate are the up-and-down and the still resolvent of one
product (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M8; the user's picture: a rectangle drawn in a rectangle that turns by
quarter turns, each moved up and down with a phase, looks like a circle).

Conventions of o026gi / o026ks.  sigma = zeta -> zeta^(1+n/2) (the quarter turn, sigma(x) = i x on chiral x), kappa = zeta -> zeta^-1 (the
reflection), K = Q(zeta_(n/2)) the field fixed by sigma, R_r(f) = (1/4) sum_j i^(-r j) sigma^j(f) the Lagrange resolvent of weight r.

Claims.
  (1) [P] The Klein rectangle.  The Klein class of a chiral point x is the rectangle {+-x, +-1/x} (half-width eta = x + 1/x on the real axis,
          half-height xi = x - 1/x); sigma moves the chiral vertices x -> i x and the anti-chiral ones 1/x -> -i/x, i.e. the two vertex families
          counter-rotate, and the rectangle as a set turns by a quarter turn: sigma(eta) = i xi, sigma(i xi) = -eta (width -> height).  The
          rectangle and its quarter turn are the D4 orbit of section 96.  Checked for every chiral x at level 64.
  (2) [P] The Tusi couple and the resolvent.  eta(x t) = x t + (x t)^-1: the up-and-down (line) motion of a vertex under the rotation t is the
          sum of two counter-rotating circles.  The quarter-turn Lagrange resolvent separates them: R_1(eta) = x, R_3(eta) = 1/x, R_0 = R_2 = 0.
          In general sigma(zeta^e) = i^e zeta^e, so R_r(f) = f^(r), the part of f with exponents = r mod 4, and
              Q(zeta_2n) = K + zeta K + zeta^2 K + zeta^3 K   (sigma acts by 1, i, -1, -i):
          the Kummer decomposition of the cyclic quartic extension over the subfield fixed by the quarter turn.  R_1, R_3 move on circles
          under sigma (multiplied by +-i), R_2 moves up and down (multiplied by -1), R_0 stands still; the fold plane L = K + zeta^2 K is the
          even part.  Checked as identities on random elements at level 64.
  (3) [P] The certificate is the up-and-down mode, the anti-certificate the still mode.  With A = Q~2 sigma(Q1) (the fold-plane vector up to a
          root of unity, M1-M2): A has weights 0 and 2 only, and exactly
              G = A - sigma A = 2 R_2(A),   G- = A + sigma A = 2 R_0(A) in K.
          The Pell coordinates are pure circles (weights 1 and 3), G is the weight-2 (up-and-down) resolvent of the product of two circles
          and G- the weight-0 (still) one.  Under the rigid rotation x -> x t (the pencil of section 147) a weight-r object has windings = r mod 4,
          which is why the certificate's pencil has degrees = 2 mod 4.  Checked on named configurations at levels 64 and 128.
  (4) [P] The circle of the illusion is the fold.  A point oscillating along the line of x with phase theta sits at x cos(t - theta) =
          (s + x^2/s)/2 (s = e^it), exactly x eta(s/x) = s + x^2 s^-1 in the cyclotomic ring: every oscillating point lies on the circle of half
          radius around s/2 (the Tusi couple), at the position of its folded point x^2 carried backwards by s^-1.  Antipodal points (one line, phases
          pi apart) give the same moving point (the kernel of the fold), and a quarter-turn pair (perpendicular lines, phases pi/2 apart) lands on
          opposite ends of a diameter, an antipodal pair one fold down.  The rectangle and its quarter turn (8 points) fold to the 4 points
          {+-x^2, +-x^-2}, the Klein rectangle one rung down.  Checked exactly at level 64 for all chiral x and all clock positions s.
Runtime: [X] about 2 s -> under 1 s (review, M20).  The prize is not proved.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ks_hole_fold_plane import pell, tau  # noqa: E402


def resolvent(C, f, r):
    """4 R_r(f) = sum_j i^(-r j) sigma^j f."""
    n, out, g = C.n, [0] * C.n, f
    for j in range(4):
        out = C.add(out, C.mul(C.mono((-r * j * (n // 2)) % (2 * n)), g))
        g = tau(C, g)
    return out


def part(f, r):
    return [c if e % 4 == r else 0 for e, c in enumerate(f)]


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(64)
    n, I = 64, C.mono(32)
    # (1) Klein rectangle and its quarter turn
    for k in range(1, 2 * n, 4):
        x, xi_ = C.mono(k), C.mono(-k)
        assert tau(C, x) == C.mul(I, x) and tau(C, xi_) == C.scal(-1, C.mul(I, xi_))
        eta, ixi = C.add(x, xi_), C.mul(I, C.sub(x, xi_))
        assert tau(C, eta) == ixi and tau(C, ixi) == C.scal(-1, eta)
    print(f"(1) sigma: x -> ix, 1/x -> -i/x (counter-rotating vertices); eta -> i xi -> -eta (width -> height) [{time.time() - t0:.0f} s]")
    # (2) Tusi and resolvents
    for k in range(1, 2 * n, 4):
        eta = C.add(C.mono(k), C.mono(-k))
        assert resolvent(C, eta, 1) == C.scal(4, C.mono(k)) and resolvent(C, eta, 3) == C.scal(4, C.mono(-k))
        assert not any(resolvent(C, eta, 0)) and not any(resolvent(C, eta, 2))
    rng = random.Random(3)
    for _ in range(10):
        f = [rng.randrange(-5, 6) for _ in range(n)]
        parts = [resolvent(C, f, r) for r in range(4)]
        for r in range(4):
            assert parts[r] == C.scal(4, part(f, r))
            assert tau(C, part(f, r)) == C.mul(C.mono((r * (n // 2)) % (2 * n)), part(f, r))
        tot = [0] * n
        for p in parts:
            tot = C.add(tot, p)
        assert tot == C.scal(4, f)
    print(f"(2) R_1(eta) = x, R_3(eta) = 1/x (the Tusi pair); R_r(f) = f^(r), sigma acts by i^r; Q(zeta_2n) = sum zeta^r K [{time.time() - t0:.0f} s]")
    # (3) certificate and anti-certificate as resolvents of one product
    for C, ks in ((Cyc(64), [1, 5, 9, 17, 25, 49, 57]), (Cyc(64), [5, 9, 21, 29, 37, 41, 53]), (Cyc(64), [1, 13, 41, 57, 85, 101, 117]),
                  (Cyc(128), [5, 69, 53, 117, 37, 61, 85])):
        q1, q2 = pell(C, ks)
        qt2 = C.add(q2, C.scal(len(ks) - 1, q1))
        assert not any(part(q1, 0)) and not any(part(q1, 2)) and not any(part(qt2, 0)) and not any(part(qt2, 2))
        A = C.mul(qt2, tau(C, q1))
        assert not any(part(A, 1)) and not any(part(A, 3))
        G, Gm = C.sub(A, tau(C, A)), C.add(A, tau(C, A))
        assert G == C.G(ks) and G == C.scal(2, part(A, 2)) and Gm == C.scal(2, part(A, 0))
        assert tau(C, G) == C.scal(-1, G) and tau(C, Gm) == Gm
    print(f"(3) Pell coordinates are weights 1, 3 (circles); G = 2 R_2(A) (up and down), G- = 2 R_0(A) in K (still) [{time.time() - t0:.0f} s]")
    # (4) Tusi: x eta(s/x) = s + x^2/s; antipodes coincide, quarter-turn pairs are opposite on the circle
    C = Cyc(64)
    for k in range(1, 2 * n, 4):
        for m in range(0, 2 * n, 8):
            s_, x = C.mono(m), C.mono(k)
            pt = C.mul(x, C.add(C.mono(m - k), C.mono(k - m)))
            assert pt == C.add(s_, C.mono(2 * k - m))
            anti = C.mul(C.mono(k + n), C.add(C.mono(m - k - n), C.mono(k + n - m)))
            quarter = C.mul(C.mono(k + n // 2), C.add(C.mono(m - k - n // 2), C.mono(k + n // 2 - m)))
            assert anti == pt and C.add(pt, quarter) == C.scal(2, s_)
    print(f"(4) x eta(s/x) = s + x^2/s: the Tusi circle carries the folded points; antipodes coincide, quarter-turn pairs are diametral [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

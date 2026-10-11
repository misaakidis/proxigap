"""o026ld -- binary trigonometry in the fold plane: every pair of points is a half-angle split of its centre (the difference tree is the
half-angle cosine, the sum tree is the centre's cosine), a quarter-turn pair is the hole split of its centre, a two-pair cluster has a
closed-form Pell factor, the hole values of a pair are the centre times half-angle squares, the orientation bit is a binary digit of the
centre, and fold and dilation are the two binary shifts of the nested radicals (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M6).

Conventions of o026gi / o026ks.  theta = pi k / n for x = zeta_(2n)^k; 2cos theta = eta(k) = zeta^k + zeta^-k; Y the Pell variable, Y^2 = 2, sqrt2 = eta(n/4);
nested radicals and Gray code as in the discussion note H13.2, Viete's product and the leaf basis as in its section 22.

Claims.
  (1) [P] Pair split.  Two chiral points k_a, k_b are the centre c = (k_a + k_b)/2 split by the half-angle a = (k_b - k_a)/2 (both integers):
              e1 = eta(c) eta(a),   e2 = eta(c)^2 - 2 + eta(2a),   (Y - eta_a)(Y - eta_b) = (eta(c)^2 + eta(2a)) - eta(c) eta(a) Y  mod (Y^2 - 2),
          i.e. 2cos(phi - alpha) + 2cos(phi + alpha) = 2cos phi 2cos alpha (prosthaphaeresis) and its product companion.  The half-angle cosine
          eta(a) has depth 2^v2(k_b - k_a), the pair energy (the difference tree, section 125), and the centre cosine eta(c) has depth 2 (the
          sum tree's base).  Antipodal pairs (alpha = pi/2, eta(a) = 0) are pure scalars, section M3's shear.  Checked on random pairs.
  (2) [P] The hole split.  A quarter-turn pair is its centre (the short-arc midpoint) split by the hole angle pi/4: with C = eta(centre),
              e1 = sqrt2 C,   e2 = C^2 - 2,   Pell factor C (C - sqrt2 Y),
          and two quarter-turn pairs (centres C_a, C_b) give the closed form  C_a C_b [(C_a C_b + 4) - sqrt2 (C_a + C_b) Y]  mod (Y^2 - 2).
          The hole values are W+- = C (C -+ 2), and C - 2 = (y - 1/y)^2, C + 2 = (y + 1/y)^2 with y = zeta_(4n)^centre the half-angle point:
          a quarter-turn pair's hole ratio W-/W+ is a perfect square one level up, -cot^2 of the half centre angle.  Checked on random clusters
          at level 64 (two orientations per pair), the half-angle squares in Z[zeta_256] (one level up).  In the Pell algebra the cluster is
          2 C_a C_b (Y - C_a/sqrt2)(Y - C_b/sqrt2): each pair acts as one virtual point of cosine C/sqrt2, while its e1 = sqrt2 C is twice that.
  (3) [P] Orientation.  The orientation bit of a quarter-turn pair (top bit of k + k' + 2 mod 2n, section 125) is bit M - 1 of (centre + 1) mod n:
          whether the centre, one click on, lies in the second quarter mod pi, i.e. sin 2(theta_c + pi/n) < 0.  Checked on the same clusters.
  (4) [P] The two binary shifts.  The fold x -> x^2 doubles theta, 2cos 2theta = (2cos theta)^2 - 2: it strips the outermost radical (the top Gray
          layer).  The dilation k -> 2k - 1 inserts a 0 at bit 2 of k (bits >= 2 move up one, bits 0, 1 = 1, 0 stay): every dilated point gets the
          same innermost layer, the hole label of class 1 mod 8, and the old layers move one level out.  So a dilated configuration is
          bottom-aligned and a newborn needs both hole labels (both classes mod 8).  Checked on all chiral k mod 256.
  (5) [T] Towers in half-angle depths (data of o026lc).  With v(2cos(pi/2^j)) = n/2^(j-1) (j >= 2): along the no-octagon square tower
          tie offset = -v(2cos pi/4) + 4, excT = 2 v(2cos pi/4) + 2 v(2cos pi/16) - 12, floor excess = v(2cos pi/4) + 2 v(2cos pi/16) - 8;
          after healing, the octagon and orbit towers have floor excess v(2cos pi/4) + v(2cos pi/8) = 3n/4.  Every quantity that scales is a
          depth of a special half-angle cosine (the quarter-turn split pi/4, the interlacing pi/16, the octagon pi/8); the tower constants
          -12, -8, 0 are the only non-scaling data.  Checked at 64, 128, 256.
Runtime: [X] about 5 s -> under 1 s (review, M20).  The prize is not proved.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def eta(C, k):
    return C.add(C.mono(k), C.mono(-k))


def pellrem(C, ks):
    a, b = [0] * C.n, C.mono(0)
    for k in ks:
        v = eta(C, k)
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b))
    return b, a          # omega = b + a Y mod (Y^2 - 2)


def centre(n, k, kp):
    d = n // 2 if (kp - k) % (2 * n) == n // 2 else -(n // 2)
    assert (kp - k - d) % (2 * n) == 0
    return (k + d // 2) % (2 * n)


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    N2, M = 2 * n, n.bit_length() - 1
    rng = random.Random(7)
    r2 = eta(C, n // 4)
    two = C.scal(2, C.mono(0))
    # (1) pair split
    for _ in range(40):
        ka, kb = rng.sample(range(1, N2, 4), 2)
        c, a = (ka + kb) // 2, (kb - ka) // 2
        Cc, ca = eta(C, c), eta(C, a)
        assert C.add(eta(C, ka), eta(C, kb)) == C.mul(Cc, ca)
        assert C.mul(eta(C, ka), eta(C, kb)) == C.add(C.sub(C.mul(Cc, Cc), two), eta(C, 2 * a))
        b, al = pellrem(C, [ka, kb])
        assert b == C.add(C.mul(Cc, Cc), eta(C, 2 * a)) and al == C.scal(-1, C.mul(Cc, ca))
        assert C.val(Cc) == 2 and (C.val(ca) == 2 ** v2((kb - ka) % N2) if (kb - ka) % N2 != n else C.val(ca) is None)
    print(f"(1) pair split: e1 = C 2cos(alpha), e2 = C^2 - 2 + 2cos(2 alpha), Pell factor (C^2 + 2cos 2alpha) - C 2cos(alpha) Y; "
          f"v(2cos alpha) = pair energy, v(C) = 2 [{time.time() - t0:.0f} s]")
    # (2), (3) hole split, clusters, orientation
    count = 0
    while count < 100:
        ka, kb = rng.randrange(1, N2, 4), rng.randrange(1, N2, 4)
        if (ka - kb) % (n // 2) == 0:
            continue
        ka2 = (ka + rng.choice([n // 2, 3 * n // 2])) % N2
        kb2 = (kb + rng.choice([n // 2, 3 * n // 2])) % N2
        ca, cb = centre(n, ka, ka2), centre(n, kb, kb2)
        Ca, Cb = eta(C, ca), eta(C, cb)
        b1, a1 = pellrem(C, [ka, ka2])
        assert C.add(eta(C, ka), eta(C, ka2)) == C.mul(r2, Ca) and C.mul(eta(C, ka), eta(C, ka2)) == C.sub(C.mul(Ca, Ca), two)
        assert b1 == C.mul(Ca, Ca) and a1 == C.scal(-1, C.mul(r2, Ca))
        b, a = pellrem(C, [ka, ka2, kb, kb2])
        CC = C.mul(Ca, Cb)
        assert b == C.mul(CC, C.add(CC, C.scal(4, C.mono(0)))) and a == C.scal(-1, C.mul(CC, C.mul(r2, C.add(Ca, Cb))))
        orient = (((ka + ka2 + 2) % N2) >> M) & 1
        assert orient == ((((ca + 1) % n) >> (M - 1)) & 1)
        count += 1
    # hole values as half-angle squares, one level up (Z[zeta_(4n)] = Cyc(2n), exponents doubled)
    D = Cyc(2 * n)
    for k in range(1, N2, 4):
        cen = (k + n // 4) % N2                                  # centre of the pair (k, k + n/2)
        Cc = D.add(D.mono(2 * cen), D.mono(-2 * cen))            # eta(centre) at level 4n
        y, yi = D.mono(cen), D.mono(-cen)                        # half-angle point zeta_(4n)^centre
        sq_m, sq_p = D.mul(D.sub(y, yi), D.sub(y, yi)), D.mul(D.add(y, yi), D.add(y, yi))
        assert D.sub(Cc, D.scal(2, D.mono(0))) == sq_m and D.add(Cc, D.scal(2, D.mono(0))) == sq_p
    print(f"(2)-(3) quarter-turn pair = hole split C(C - sqrt2 Y), e1 = sqrt2 C; two-pair closed form; hole values C(y -+ 1/y)^2; "
          f"orientation = bit M-1 of centre + 1 ({count} clusters) [{time.time() - t0:.0f} s]")
    # (4) the two binary shifts
    for k in range(1, 256, 4):
        kd = 2 * k - 1
        assert kd % 8 == 1 and (kd >> 3) == (k >> 2) and (kd & 7) == 1
    print(f"(4) dilation inserts a 0 at bit 2: every dilated point is 1 mod 8 and the old bits move up one [{time.time() - t0:.0f} s]")
    # (5) tower formulas
    dep = lambda nn, j: nn >> (j - 1)                            # v(2cos(pi/2^j)) at level nn, j >= 2
    towers = {64: (-28, 68), 128: (-60, 148), 256: (-124, 308)}
    for nn, (off, ex) in towers.items():
        assert off == -dep(nn, 2) + 4 and ex == 2 * dep(nn, 2) + 2 * dep(nn, 4) - 12 and off + ex == dep(nn, 2) + 2 * dep(nn, 4) - 8
    for nn, fe in ((128, 96), (256, 192)):
        assert fe == dep(nn, 2) + dep(nn, 3)
    print(f"(5) tower depths are half-angle depths: offset -v(2cos pi/4) + 4, excT 2v(2cos pi/4) + 2v(2cos pi/16) - 12; healed towers v(2cos pi/4) + v(2cos pi/8) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

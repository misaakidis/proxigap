"""o026ku -- the geometry of the fold plane at the three places: the fold circle c^2 - d s^2 = 1 (d = zeta_(n/2)) is Minkowski-like, its
right angle is missing exactly at 2 (and present at infinity and at the prize prime), the fold doubles the angle (expanding at infinity,
contracting by one turn at 2, permuting at p), and in binary the depth bounds read as "the fold cosine loses at most so many binary digits"
(framework note section 157).

Conventions of o026kp: q1, q~2 = q2 + (N - 1) q1 the cosine Pell coordinates, sigma = sigma_(1 + n/2) the fold-plane involution, z = q~2 sigma(q1),
2T = z + sigma(z) (the certificate G), 2 zeta_n D = z - sigma(z) (the anti-certificate), h^2 = N(q1) N(q~2) with v(h) = w = v(q1) + v(q~2).

Claims.
  (1) [P] Lagrange with the Minkowski sign: (2T)^2 - (2 zeta_n D)^2 = 4 z sigma(z), i.e. T^2 - d D^2 = h^2 with d = zeta_n^2 = zeta_(n/2): with
          c = T/h, s = D/h the fold angle is a point of the conic c^2 - d s^2 = 1 (Euclidean would be d = -1, Minkowski d = +1; 2-adically
          d = 1 + O(pi^4)).  Checked exactly.
  (2) [P] The right angle c = 0 needs s^2 = -1/d.  At 2 it is missing: -1/d = (i zeta_n^-1)^2 and i zeta_n^-1 is moved by sigma (it is not in
          Q_2(zeta_(n/2))), so -1/d is a non-square there and the 2-adic fold circle does not contain the right angle.  At the prize prime
          p = 1 mod 2n it is present (-1/d is a square mod p; p = 257 at n = 64), and at infinity every conic has it.  Checked.
  (3) [T] The 2-adic triangle obeys Cauchy-Schwarz: on 60 random seven-point configurations at level 64 (scratch run triangle.py) both legs
          satisfy |T|, |D| <= |h|; in the tie case |D| = |h| (56 of 60) and the certificate leg is shorter by 4..60 ticks (= 4 mod 8).  Hence the
          sentence of section 55 "an accident is a right triangle whose hypotenuse is shorter than a leg" is [X]: the accident is the adjacent
          leg shrinking while the opposite leg matches the hypotenuse, a near-right angle; what is non-Euclidean is that the right angle
          itself is missing (claim 2).  Re-checked on four named rows.
  (4) [T] The fold doubles the angle: z -> z^2 sends (c, s) to (c^2 + d s^2, 2cs), so the doubled angle sits within one turn plus the old
          deviation of a straight angle: v(odd channel of z^2) - v(even channel) = n + |v(T) - v(D)| on the named rows (84, 132, 132, 76).
          At infinity doubling expands angles by |2| = 2, at 2 it contracts by |2|_2 = 1/2 (one turn of depth per fold), at p it permutes;
          |2|_inf |2|_2 prod_p |2|_p = 1.
  (5) [D] Binary: with |x|_2 = 2^(-v(x)/n), the excess over the tie is -n log2 |cos phi|_2.  Hensel (section 49, non-square case) says
          |cos phi|_2 >= 1/2: the fold cosine loses at most one binary digit; the prize's depth target excess <= 2n - 16 says the certificate
          loses at most 2 - 16/n binary digits beyond its floor.
Runtime: about 2 s.  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import galois  # noqa: E402


def pell(C, ks):
    n = C.n

    def qs(vs):
        a, b = [0] * n, C.mono(0)
        for v in vs:
            a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b))
        e = [C.mono(0), [0] * n, [0] * n, [0] * n]
        for v in vs:
            for r in range(3, 0, -1):
                e[r] = C.add(e[r], C.mul(v, e[r - 1]))
        return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))
    q1, q2 = qs([C.add(C.mono(k), C.mono(-k)) for k in ks])
    return q1, C.add(q2, C.scal(len(ks) - 1, q1))


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    sig = 1 + n // 2
    rows = (([1, 13, 41, 57, 85, 101, 117], 72, 20, 0, 84), ([1, 5, 9, 17, 33, 37, 113], 144, 68, 0, 132),
            ([1, 5, 9, 25, 33, 41, 49], 80, 68, 0, 132), ([25, 33, 53, 65, 85, 113, 121], 132, 0, 12, 76))
    for ks, w0, t0w, d0w, dbl in rows:
        q1, qt = pell(C, ks)
        z, zs = C.mul(qt, galois(C, q1, sig)), C.mul(q1, galois(C, qt, sig))
        twoT, twozD = C.add(z, zs), C.sub(z, zs)
        assert twoT == C.G(ks)
        assert C.sub(C.mul(twoT, twoT), C.mul(twozD, twozD)) == C.scal(4, C.mul(z, zs))  # (1)
        w = C.val(q1) + C.val(qt)
        vT, vD = C.val(twoT) - n, C.val(twozD) - n
        assert (w, vT - w, vD - w) == (w0, t0w, d0w) and vT >= w and vD >= w, (ks, w, vT - w, vD - w)  # (3)
        z2 = C.mul(z, z)
        z2s = galois(C, z2, sig)
        assert C.val(C.sub(z2, z2s)) - C.val(C.add(z2, z2s)) == dbl == n + abs(vT - vD)  # (4)
    print(f"(1),(3),(4) Lagrange with the Minkowski sign; legs never longer than the hypotenuse; doubling adds a turn to the deviation [{time.time() - t0:.0f} s]")
    # (2) the right angle: -1/d = (i zeta_n^-1)^2, with i zeta_n^-1 not fixed by sigma (not in the level-n/4 field)
    i_ = C.mono(n // 2)
    r = C.mul(i_, C.mono(-2))                      # i * zeta_n^-1, zeta_n = zeta_2n^2
    minus_inv_d = C.scal(-1, C.mono(-4))           # -1/d, d = zeta_(n/2) = zeta_2n^4
    assert C.mul(r, r) == minus_inv_d
    assert galois(C, r, sig) == C.scal(-1, r) and galois(C, minus_inv_d, sig) == minus_inv_d
    p = 257
    g = next(a for a in range(2, p) if all(pow(a, (p - 1) // q, p) != 1 for q in (2,)))
    rt = pow(g, (p - 1) // 128, p)                 # a primitive 128th root of unity mod 257 = zeta_2n at n = 64
    assert pow(rt, 64, p) == p - 1
    d_p = pow(rt, 4, p)
    x = (-pow(d_p, p - 2, p)) % p
    assert pow(x, (p - 1) // 2, p) == 1            # -1/d is a square mod p: the right angle exists at the prize prime
    print(f"(2) -1/d = (i zeta_n^-1)^2 with sigma(i zeta_n^-1) = -i zeta_n^-1: non-square at 2; a square mod {p} [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

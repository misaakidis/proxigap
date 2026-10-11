"""o026kj -- the rotation pencil: along its rotation circle the certificate is a polynomial of degree N in t^4, its content is a Gauss
norm (the certificate at an odd-order twist), its Weierstrass degree is four times the multiplicity of s = 1 in the residue polynomial,
and the excess splits into a content part (turns, byte-aligned) and a root part (rotation zeros near the configuration); seeds as
deformations of the identically-zero pencil; the octagon as the only source of lift dependence and of skeleton n - 20 at level 64
(framework note section 147).

Conventions of o026gi (Cyc, G, val), clock 2n, chiral exponents k = 1 mod 4, floor = 4N + n + E_min, excess = v(G) - floor.
Rotation pencil: G(x t) = sum_d A_d(x) t^d (A_d the homogeneous components of the universal polynomial at x), computed exactly by the
DFT over the 2n clock rotations t = zeta^m.

Claims.
  (1) [P] For odd N the Pell coordinates q1, q2 are odd functions of the alphabet (the element is b + aJ and prod(J + v) = (-1)^N sigma(b + aJ)
          with sigma: J -> -J); the quarter turn sends the cosine alphabet to i xi and the sine alphabet to -eta, so G(i x) = -G(x) and only
          total degrees d = 2 mod 4 occur.  The formal degree of G in x is at most 2N + 2 = 0 mod 4, hence |d| <= 2N and
              G(x t) = t^(-2N) P_x(t^4),   deg P_x <= N,   P_x(1) = G(x).
          Checked exactly (DFT over all rotations) for N = 5, 7, 9 at level 32 and N = 7 at level 64.
  (2) [P] Content and Weierstrass degree.  Let mu = min_j v(c_j) over the coefficients of P_x and Pbar in F_2[s] the residue of P_x / pi^mu.
          Since (1 + T)^4 - 1 = T^4 mod pi, the power series g(T) = G(x zeta^-1 (1 + T)) of the dilation tower (section 148) has Weierstrass
          degree lambda = 4 ord_{s=1} Pbar <= 4N, with equality iff Pbar = (s + 1)^N: residues 111111 -> 110011 (N = 5), 11111111 (N = 7),
          1100000011 (N = 9).  And mu is a Gauss norm: mu = v(G(omega x)) for any odd-order root of unity omega with Pbar(omega^4) != 0 (a
          primitive cube root when Pbar = (s+1)^N), so the turns part of the depth is the certificate at an odd-order twist, where the
          residue field is F_4 and eta = 1 is a unit.  Checked: on generic configurations Pbar = (s+1)^N and v(G) = mu + 4N (N = 5, 7, 9).
  (3) [T] The split excess = kappa + rho, kappa = mu - n - E_min (content), rho = v(G) - mu - 4N (rotation zeros), over 1,100 seven-point
          configurations at level 64 (all 715 Galois representatives at lift 0 plus 7 random lifts of each of the 55 octagon representatives;
          scratch run pencil64.py of this session, about 10 min): only two residues occur, (s+1)^7 on 984 and s(s+1)^5 on 116 (one rotation
          zero escapes to 0 and one to infinity); kappa is a multiple of 8, at most 56 = n - 8; kappa - skeleton is 0 exactly when the skeleton
          is 0 mod 8 and is 4 or 12 otherwise; rho = -8 exactly on the escaped residue, otherwise rho in {0, 8, 16, 24, 48}, and rho > 0 needs an
          octagon except on 8 two-pair configurations (rho = 8).  So u = (kappa - skeleton) + rho: the alignment padding is content, the rest of
          the lift effect is a rotation zero approaching the configuration.  Named rows re-checked here.
  (4) [T] Octagons at level 64 (scratch run oct64.py, all 280 two-pair and 35 three-pair representatives x 128 lifts): skeleton 44 = n - 20 and
          any lift dependence occur only on class sets containing a full octagon {c, c + 16, c + 32, c + 48}; without one every seed is
          lift-independent with skeleton <= 36 and excess <= 48.  By the offset of the two quarter-turn pairs (the 280 two-pair representatives,
          inline scratch run): the maximal skeleton is 24, 36, 44 for v2(offset) = 2, 3, 4, i.e. it grows with how interlaced the two pairs are
          (offset n/4 = the octagon), as the peer's Cheung-Marks reading of section 149 predicts.  Re-checked on four representatives.
  (5) [P] Seeds deform the zero pencil: an antipodal pair (x_a, -x_a) puts the double root s = -x_a^-4 into P_x (the factor (2 - eta_a^2)^2 of
          section 116 along the rotation), and two disjoint antipodal pairs make P_x vanish identically (G_3 = 0).  Checked exactly.
  (6) [T] The double Taylor expansion of a two-pair seed around the double antipodal coset (x_a' = -x_a u, x_b' = -x_b w, u, w in {+-i}):
          the two first-order terms (u - 1) h10 and (w - 1) h01, h10 = -(2 - eta_b^2)^2 d/du G5(x_a, -x_a u, r)|_{u=1}, always have equal depth
          (16/16 seeds in the scratch run seedtaylor.py, re-checked on 2 here), so the residue field F_2 forces a tie at first order and the
          seed's leading term is never first order.
  (7) [T] The residue by the binary digits of N: (s+1)^N = prod over the bits b of N of (s^(2^b) + 1) over F_2, and the escaped residue replaces
          exactly the 2^1-digit factor s^2 + 1 by s.  On 40 random seeds per N at level 64 escapes occurred for N = 7 and N = 11 (N = 3 mod 4) and
          never for N = 5, 9.  Named rows: a five- and a nine-point seed with the generic residue, an eleven-point escape s(s^8+1)(s+1).
Runtime: about 20 s.  The prize is not proved.
"""
import itertools
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def spectrum(C, ks):
    """All homogeneous components A_d (d in range(-2N-4, 2N+5)) of the certificate at x, exactly."""
    n, N2 = C.n, 2 * C.n
    vals = [C.G([(k + m) % N2 for k in ks]) for m in range(N2)]
    A = {}
    for d in range(-2 * len(ks) - 4, 2 * len(ks) + 5):
        s = [0] * n
        for m in range(N2):
            s = C.add(s, C.mul(C.mono((-m * d) % N2), vals[m]))
        assert all(c % N2 == 0 for c in s)
        A[d] = [c // N2 for c in s]
    return A, vals[0], vals[n // 2]


def pencil(C, ks):
    A, G, Gi = spectrum(C, ks)
    N = len(ks)
    present = sorted(d for d, a in A.items() if any(a))
    coeffs = [A[4 * j - 2 * N] for j in range(N + 1)]
    return present, coeffs, G, Gi


def split(C, ks):
    n, N = C.n, len(ks)
    present, coeffs, G, _ = pencil(C, ks)
    vs = [C.val(c) for c in coeffs]
    mu = min(v for v in vs if v is not None)
    resid = "".join("1" if v == mu else "0" for v in vs)
    E = min(energy(S, n) for S in itertools.combinations(ks, 5))
    vG = C.val(G)
    return vG - (4 * N + n + E), mu - n - E, vG - mu - 4 * N, resid


def skeleton(C, cs):
    eta = [C.add(C.mono(k), C.mono(-k)) for k in cs]
    s = [0] * C.n
    for S in itertools.combinations(range(len(cs)), 5):
        r = C.mono(0)
        for i, j in itertools.combinations(S, 2):
            r = C.mul(r, C.sub(eta[i], eta[j]))
        s = C.add(s, r)
    return C.val(s) - 20 - min(energy(S, C.n) for S in itertools.combinations(cs, 5))


def lifted(cs, L, n):
    return [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]


if __name__ == "__main__":
    t0 = time.time()
    C32, C64 = Cyc(32), Cyc(64)
    # (1) parity and degree range
    for C, ks in ((C32, [1, 9, 13, 29, 37]), (C32, [1, 5, 9, 13, 17, 21, 25]), (C32, [1, 5, 9, 13, 17, 21, 25, 29, 33]),
                  (C64, [1, 13, 37, 45, 69, 85, 117])):
        present, coeffs, G, Gi = pencil(C, ks)
        N = len(ks)
        assert Gi == C.scal(-1, G), ("claim 1 parity", ks)
        assert present and all(d % 4 == 2 and abs(d) <= 2 * N for d in present), ("claim 1 degrees", ks, present)
        total = [0] * C.n
        for c in coeffs:
            total = C.add(total, c)
        assert total == G  # P_x(1) = G(x)
    print(f"(1) G(ix) = -G(x); degrees = 2 mod 4 within [-2N, 2N]; P_x(1) = G(x)  (N = 5, 7, 9) [{time.time() - t0:.0f} s]")
    # (2) generic residues (s+1)^N and v(G) = mu + 4N
    for ks in ([1, 9, 21, 45, 101], [1, 13, 41, 57, 85, 101, 117], [1, 5, 9, 29, 53, 61, 77, 105, 121]):
        N = len(ks)
        ex, kappa, rho, resid = split(C64, ks)
        assert resid == "".join(str(comb(N, j) % 2) for j in range(N + 1)) and rho == 0 and ex == kappa, ("claim 2", ks, ex, kappa, rho, resid)
    print(f"(2) generic residue (s+1)^N and v(G) = mu + 4N for N = 5, 7, 9 [{time.time() - t0:.0f} s]")
    # (3) named rows of the level-64 split table: (class set, lift, excess, kappa, rho, residue)
    rows = (([1, 5, 9, 25, 49, 53, 61], 0, 16, 16, 0, "11111111"),
            ([1, 5, 17, 25, 33, 49, 61], 0, 48, 56, -8, "01100110"),
            ([1, 5, 9, 17, 33, 37, 49], 98, 96, 48, 48, "11111111"),
            ([1, 5, 9, 25, 33, 49, 57], 0, 48, 40, 8, "11111111"),
            ([1, 5, 21, 25, 37, 53, 61], 69, 72, 48, 24, "11111111"))
    for cs, L, ex0, ka0, rho0, res0 in rows:
        got = split(C64, lifted(cs, L, 64))
        assert got == (ex0, ka0, rho0, res0), ("claim 3", cs, L, got)
    assert skeleton(C64, [1, 5, 17, 25, 33, 49, 61]) == 44 and skeleton(C64, [1, 5, 9, 25, 49, 53, 61]) == 16
    print(f"(3) excess = kappa + rho on five named rows (escape: kappa 56, rho -8; orbit lift 98: rho 48) [{time.time() - t0:.0f} s]")
    # (4) octagon: lift dependence only with an octagon
    floor = lambda cs: 28 + 64 + min(energy(S, 64) for S in itertools.combinations(cs, 5))
    exs = {C64.val(C64.G(lifted([1, 5, 9, 17, 33, 37, 49], L, 64))) - floor([1, 5, 9, 17, 33, 37, 49]) for L in range(128)}
    assert min(exs) == 48 and max(exs) == 112, exs
    exs = {C64.val(C64.G(lifted([1, 5, 9, 25, 33, 41, 49], L, 64))) - floor([1, 5, 9, 25, 33, 41, 49]) for L in range(128)}
    assert exs == {40}, exs
    assert skeleton(C64, [1, 5, 9, 25, 33, 41, 49]) == 36 and skeleton(C64, [1, 5, 25, 37, 49, 57, 61]) == 24
    print(f"(4) octagon orbit spreads 48..112 over the lifts; the no-octagon seed (1,5,9,25,33,41,49) is lift-independent (40) [{time.time() - t0:.0f} s]")
    # (5) antipodal pair -> double root s = -x_a^-4; two pairs -> zero pencil
    n, N2 = 64, 128
    ks = [1, 65, 13, 41, 85, 101, 117]
    _, coeffs, _, _ = pencil(C64, ks)
    s0 = C64.mono((n - 4 * ks[0]) % N2)
    P, dP, pw = [0] * n, [0] * n, C64.mono(0)
    for j, c in enumerate(coeffs):
        P = C64.add(P, C64.mul(c, pw))
        if j + 1 < len(coeffs):
            dP = C64.add(dP, C64.scal(j + 1, C64.mul(coeffs[j + 1], pw)))
        pw = C64.mul(pw, s0)
    assert C64.val(P) is None and C64.val(dP) is None and any(any(c) for c in coeffs)
    _, coeffs, _, _ = pencil(C64, [1, 65, 13, 77, 85, 101, 117])
    assert all(not any(c) for c in coeffs)
    print(f"(5) one antipodal pair: double root at s = -x_a^-4; two pairs: the pencil vanishes identically [{time.time() - t0:.0f} s]")
    # (6) seeds: the first-order terms of the double expansion have equal depth
    one = C64.mono(0)

    def nd(ka, rest):
        vals = [C64.G([ka, (ka + n + m) % N2] + rest) for m in range(N2)]
        tot = [0] * n
        for e in range(-4, 5):
            s = [0] * n
            for m in range(N2):
                s = C64.add(s, C64.mul(C64.mono((-m * e) % N2), vals[m]))
            tot = C64.add(tot, C64.scal(e, [c // N2 for c in s]))
        return tot

    hole = lambda k: C64.sub(C64.scal(2, one), C64.mul(C64.add(C64.mono(k), C64.mono(-k)), C64.add(C64.mono(k), C64.mono(-k))))
    for ks in ([1, 33, 17, 49, 5, 9, 21], [5, 37, 13, 45, 1, 25, 113]):
        r = ks[4:]
        h10 = C64.mul(C64.mul(hole(ks[2]), hole(ks[2])), nd(ks[0], r))
        h01 = C64.mul(C64.mul(hole(ks[0]), hole(ks[0])), nd(ks[2], r))
        du = C64.sub(C64.mono((ks[1] - ks[0] + n) % N2), one)
        dw = C64.sub(C64.mono((ks[3] - ks[2] + n) % N2), one)
        assert C64.val(C64.mul(du, h10)) == C64.val(C64.mul(dw, h01)), ("claim 6", ks)
    print(f"(6) two-pair seeds: the two first-order terms have equal depth (forced F_2 tie) [{time.time() - t0:.0f} s]")
    for ks, res in (([1, 81, 97, 49, 61], "110011"), ([9, 13, 17, 85, 29, 41, 113, 57, 61], "1100000011"),
                    ([1, 69, 77, 17, 21, 97, 101, 109, 113, 121, 125], "011000000110")):
        ex, kappa, rho, resid = split(C64, ks)
        assert resid == res, (ks, resid)
    print(f"(7) residues by the binary digits of N: 110011 (N = 5), 1100000011 (N = 9), escape 011000000110 (N = 11) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

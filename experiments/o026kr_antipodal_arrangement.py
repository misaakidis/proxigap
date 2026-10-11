"""o026kr -- all points at once: why nine coefficients, the antipodal arrangement, the full horizon polygon, and the seven-point split into
an antipodal interpolant and a remainder (framework section 155).

Claims.
  (1) [P] / [T] why nine.  Each Pell coordinate is quadratic in the alphabet of each point, so the certificate has span 8 in every variable
          (Laurent exponents -4..4), for every N: the number of coefficients per point does not grow with the induction.  Checked by the DFT over
          all 2n positions of one point, N = 5, 7, 9, 11 at level 64.
  (2) [P] / [T] the full horizon polygon.  All n/2 chiral points of the horizon (n/4 antipodal pairs) have certificate
          G = -2 prod_classes (-(x^2 + x^-2)^2), of depth exactly 3n (section 116 applied n/4 times, G_0 = -2).  Exact at n = 16, 32, 64.
  (3) [P] the antipodal arrangement.  G_N restricted to x_j = -x_i is -(x_i^2 + x_i^-2)^2 G_(N-2)(rest), and prod_(i<j)(x_i + x_j) has span N - 1 in
          every variable, so G_N = I_N + prod_(i<j)(x_i + x_j) H_N with I_N interpolated from the antipodal data and H_N of span 9 - N: no
          remainder for N >= 10 (section 152), a constant-span remainder at N = 9, span 2 at N = 7, and at N = 5 (G_3 = 0) the whole certificate,
          G_5 = prod(x_i + x_j) H_5.  [T] v(G_5) - v(prod_(i<j)(x_i + x_j)) = n + 20 on 200 random five-point configurations at level 64 and 100
          at level 128: the five-point lemma says H_5 has constant depth n + 20, and the pair sum over all pairs is the depth of the antipodal
          Vandermonde (the visibility bound of section 104).
  (4) [T] the seven-point split.  Adding one point Y to six, Y^4 G(A + [Y]) = I(Y) + R(Y), with I the Lagrange interpolant through the six antipodal
          nodes (five-point certificates, no accidents) and R = prod_c (Y + x_c) Q(Y), deg Q <= 2.  Level 64 (the section-110 orbit with 20 random
          lifts, 40 random): for every choice of the added point, I and R do not tie and v(G) = min(v(I), v(R)) exactly when the excess is <= 48;
          for excess >= 64 (all octagons) I and R tie for every choice and cancel by excess - 48 at most (so up to 64 = n).  Level 128 (violator
          lifts and random): cancellation at most 40, and excess minus the largest cancellation at most 96.  So the excess is a base part from the
          interpolant (at most 3n/4 here) plus an I-R cancellation (at most one turn here).
Runtime: about 1 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402


def claim_1():
    n, C = 64, Cyc(64)
    rng = random.Random(11)
    for N in (5, 7, 9, 11):
        A = rng.sample(range(1, n, 4), N - 1)
        Fs = [C.G(A + [a]) for a in range(2 * n)]
        present = []
        for d in range(-8, 9):
            s = [0] * n
            for a in range(2 * n):
                s = C.add(s, C.mul(C.mono(-a * d), Fs[a]))
            if C.val(s) is not None:
                present.append(d)
        assert present == list(range(-4, 5)), (N, present)


def claim_2():
    for n in (16, 32, 64):
        C = Cyc(n)
        g = C.G(list(range(1, 2 * n, 4)))
        r = C.scal(-2, C.mono(0))
        for k in range(1, n, 4):
            s = C.add(C.mono(2 * k), C.mono(-2 * k))
            r = C.scal(-1, C.mul(r, C.mul(s, s)))
        assert C.val(C.sub(g, r)) is None and C.val(g) == 3 * n


def claim_3():
    for n, trials in ((64, 200), (128, 100)):
        C = Cyc(n)
        rng = random.Random(n + 3)
        for _ in range(trials):
            ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 5))
            p = C.mono(0)
            for a, b in itertools.combinations(ks, 2):
                p = C.mul(p, C.add(C.mono(a), C.mono(b)))
            assert C.val(p) == energy(ks, n)
            assert C.val(C.G(ks)) - C.val(p) == n + 20, ks


def vandq(C, vs):
    r = C.mono(0)
    for i, l in itertools.combinations(range(len(vs)), 2):
        r = C.mul(r, C.sub(vs[l], vs[i]))
    return r


def split(C, ks, add):
    n = C.n
    A = [k for k in ks if k != add]
    nodes = [C.mono(k + n) for k in A]
    VJ, Y = vandq(C, nodes), C.mono(add)
    interp = [0] * n
    for j, kj in enumerate(A):
        t = C.mul(C.mono(4 * (kj + n)), C.G(A + [kj + n]))
        t = C.mul(t, vandq(C, [nodes[i] for i in range(len(A)) if i != j]))
        for i in range(len(A)):
            if i != j:
                t = C.mul(t, C.sub(Y, nodes[i]))
        interp = C.add(interp, C.scal(-1, t) if (len(A) - 1 - j) % 2 else t)
    full = C.mul(VJ, C.mul(C.mono(4 * add), C.G(ks)))
    R = C.sub(full, interp)
    vV = C.val(VJ)
    return C.val(full) - vV, C.val(interp) - vV, C.val(R) - vV


def claim_4():
    out = {}
    for n in (64, 128):
        C = Cyc(n)
        rng = random.Random(n)
        if n == 64:
            base = [1, 5, 9, 17, 33, 37, 49]
            cases = [sorted(k + 64 * rng.randint(0, 1) for k in base) for _ in range(20)]
            cases += [sorted(k + 64 * rng.randint(0, 1) for k in rng.sample(range(1, 64, 4), 7)) for _ in range(40)]
        else:
            base = [1, 5, 13, 17, 33, 65, 97]
            cases = [sorted(k + 128 * rng.randint(0, 1) for k in base) for _ in range(6)]
            cases += [sorted(k + 128 * rng.randint(0, 1) for k in rng.sample(range(1, 128, 4), 7)) for _ in range(6)]
        rows = []
        for ks in cases:
            Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
            exc = C.val(C.G(ks)) - 28 - n - Emin
            canc, ties = [], []
            for add in ks:
                vG, vI, vR = split(C, ks, add)
                canc.append(vG - min(vI, vR))
                ties.append(vI == vR)
                if vI != vR:
                    assert vG == min(vI, vR)
            rows.append((exc, max(canc), all(ties), any(ties)))
        if n == 64:
            for exc, mc, allt, anyt in rows:
                assert (exc >= 64) == allt == anyt == (mc > 0), (exc, mc, allt)
                assert exc - mc <= 48 and mc <= n
                if exc >= 64:
                    assert mc == exc - 48
        else:
            assert max(mc for _, mc, _, _ in rows) == 40 and max(exc - mc for exc, mc, _, _ in rows) == 96
        out[n] = sorted(set((exc, mc) for exc, mc, _, _ in rows))
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) span 8 in every variable (exponents -4..4) for N = 5, 7, 9, 11: nine coefficients per point, fixed in N")
    claim_2()
    print("(2) the full horizon polygon: G = -2 prod(-(x^2 + x^-2)^2), depth 3n, at n = 16, 32, 64")
    claim_3()
    print("(3) five points: G_5 / prod(x_i + x_j) has depth exactly n + 20 (300 configurations)")
    print(f"(4) seven-point split, (excess, largest I-R cancellation): {claim_4()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

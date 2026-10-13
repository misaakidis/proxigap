"""o026qu -- the even/odd split of Pascal's triangle as part of the fold calculus: the value split (Lucas, Kummer) is the ruler of the
binary subdivision and its height is the fold-time of the position; the position split (even/odd degrees) is a hyperbolic rotation whose
doubling is the fold; placed in the Euclidean plane the rows are the Galton board (Gaussian), the odd entries the Sierpinski gasket (three
copies, self-similar under the fold), and a row read at a vertex of the polygon is a chord to a pole raised to the n-th power
(fold calculus section XVII).

Claims.
  (1) [P] value split.  C(n, j) is odd iff the bits of j are among the bits of n (Lucas); v2 C(n, j) = s(j) + s(n - j) - s(n), s = binary digit
          sum (Kummer, the number of carries).  For a level n = 2^m: v2 C(n, j) = m - v2(j) for 0 < j < n, the ruler of the binary subdivision
          of [0, n], and m - v2(j) is the number of folds j -> 2j mod n until the position lands on 0: the height of an entry is the
          fold-time of its position.  Checked for all n <= 256.
  (2) [P] Sierpinski = the fold.  Row 2n = row n in T^2 modulo 2 (Frobenius); the number of odd entries in row n is 2^s(n); row 2^m - 1 is all
          odd, row 2^m is 1 + T^n (the square wave with one period); three copies: for n < 2^m, C(n + 2^m, j) = C(n, j) + C(n, j - 2^m) mod 2, so
          the odd set of the first 2^(m+1) rows is three translates of the odd set of the first 2^m rows (Hausdorff dimension log 3 / log 2).
  (3) [P] position split = hyperbolic rotation.  With E_n, O_n the even- and odd-degree parts of (1 + x)^n: E_n + O_n = (1 + x)^n and
          E_n - O_n = (1 - x)^n are the chords from x to the poles -1 and +1; E_n^2 - O_n^2 = (1 - x^2)^n (Pell); the fold n -> 2n is the
          doubling E_2n = E_n^2 + O_n^2, O_2n = 2 E_n O_n, i.e. t = O/E obeys t_2n = 2t/(1 + t^2) = tanh(2 artanh t), the Einstein sum; modulo 2
          the two chords coincide ((1 - x)^n = (1 + x)^n), the poles merge and the sign is lost.  Checked as integer polynomials for n <= 64.
  (4) [T] Euclidean plane.  At a vertex x = e^(i theta) the row is the vector (1 + x)^n = (2 cos(theta/2))^n e^(i n theta/2): length the chord
          to -1 to the n-th power, direction n half-angles; |1 - x| = 2 sin(theta/2), |1 + x| = 2 cos(theta/2), their ratio tan(theta/2) the
          stereographic coordinate.  The DFT of the binomial row is cos^n of the half angle, the transform of the heat kernel.  In the
          expansion unit pi = x - 1 the row is the vertex itself, (1 + pi)^n = x^n, so at the odd vertices of the 2n-gon it equals -1: the
          sampling polynomial of section 215 vanishes there.  De Moivre-Laplace at n = 256: the
          binomial law and the Gaussian of variance n/4 differ by less than 1e-3 pointwise (Galton board).
  (5) [P] the sampling polynomial's polygon.  For n = 2^m the Newton polygon of (1 + T)^n + 1 is the single segment from (0, 1) to (n, 0)
          (Eisenstein), and the points above it are (j, m - v2(j)): the ladder of section 215, layer h with least position n/2^h, in level
          units n h + n/2^h, the half turn 3n/2 first.
Runtime: about 2 s.
"""
import cmath
import math
import time
from fractions import Fraction
from math import comb


def v2(x):
    return (x & -x).bit_length() - 1


def s(x):
    return bin(x).count("1")


def fold_time(j, n):
    t = 0
    while j % n:
        j, t = 2 * j, t + 1
    return t


def claim_1():
    for n in range(1, 257):
        for j in range(n + 1):
            c = comb(n, j)
            assert (c & 1) == (1 if j & ~n == 0 else 0)
            assert v2(c) == s(j) + s(n - j) - s(n)
    for m in range(1, 9):
        n = 2 ** m
        for j in range(1, n):
            assert v2(comb(n, j)) == m - v2(j) == fold_time(j, n)
    return True


def row_mod2(n):
    return sum((comb(n, j) & 1) << j for j in range(n + 1))


def claim_2():
    for n in range(0, 129):
        r = row_mod2(n)
        r2 = row_mod2(2 * n)
        assert r2 == sum(((r >> j) & 1) << (2 * j) for j in range(n + 1))
        assert bin(r).count("1") == 2 ** s(n)
    for m in range(1, 8):
        assert row_mod2(2 ** m - 1) == (1 << 2 ** m) - 1
        assert row_mod2(2 ** m) == 1 | (1 << 2 ** m)
        for n in range(2 ** m):
            for j in range(n + 2 ** m + 1):
                assert comb(n + 2 ** m, j) % 2 == (comb(n, j) + (comb(n, j - 2 ** m) if j >= 2 ** m else 0)) % 2
    return True


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def ppow(a, n):
    r = [1]
    for _ in range(n):
        r = pmul(r, a)
    return r


def claim_3():
    for n in range(1, 65):
        row = [comb(n, j) for j in range(n + 1)]
        E = [c if j % 2 == 0 else 0 for j, c in enumerate(row)]
        O = [c if j % 2 == 1 else 0 for j, c in enumerate(row)]
        minus = ppow([1, -1], n)
        assert [e - o for e, o in zip(E, O)] == minus
        lhs = [a - b for a, b in zip(pmul(E, E), pmul(O, O))]
        rhs = ppow([1, 0, -1], n) + [0] * (len(lhs) - 2 * n - 1)
        assert lhs == rhs[:len(lhs)]
        assert all((p - m) % 2 == 0 for p, m in zip(row, minus))
        if n <= 32:
            row2 = [comb(2 * n, j) for j in range(2 * n + 1)]
            E2 = [c if j % 2 == 0 else 0 for j, c in enumerate(row2)]
            O2 = [c if j % 2 == 1 else 0 for j, c in enumerate(row2)]
            assert [a + b for a, b in zip(pmul(E, E), pmul(O, O))] == E2
            assert [2 * a for a in pmul(E, O)] == O2
    return True


def claim_4(n=64):
    for n, u in [(n, u) for n in (16, n) for u in range(2 * n)]:
        th = math.pi * u / n
        x = cmath.exp(1j * th)
        vec = (1 + x) ** n
        pred = (2 * math.cos(th / 2)) ** n * cmath.exp(1j * n * th / 2)
        assert abs(vec - pred) < 1e-6 * (1 + abs(vec))
        assert abs(abs(1 - x) - 2 * abs(math.sin(th / 2))) < 1e-9 and abs(abs(1 + x) - 2 * abs(math.cos(th / 2))) < 1e-9
        if n <= 16:
            dft = sum(comb(n, j) * x ** j for j in range(n + 1))
            assert abs(dft - vec) < 1e-6 * (1 + abs(vec))
        if u % 2 == 1:
            assert abs(x ** n + 1) < 1e-9
    N = 256
    sig = math.sqrt(N) / 2
    err = max(abs(comb(N, j) / 2 ** N - math.exp(-((j - N / 2) ** 2) / (2 * sig * sig)) / (sig * math.sqrt(2 * math.pi))) for j in range(N + 1))
    assert err < 1e-3, err
    return err


def claim_5():
    for m in range(1, 9):
        n = 2 ** m
        pts = [(0, 1)] + [(j, m - v2(j)) for j in range(1, n)] + [(n, 0)]
        for j, h in pts[1:-1]:
            assert Fraction(h) > 1 - Fraction(j, n)
            assert n * h + j >= 3 * n // 2
        for h in range(1, m + 1):
            j = n >> h
            assert m - v2(j) == h and n * h + j == n * h + n // 2 ** h
    return True


if __name__ == "__main__":
    t0 = time.time()
    claim_1(), claim_2(), claim_3(), claim_5()
    print(f"(1)-(3),(5) Lucas/Kummer ruler = fold-time, Sierpinski = Frobenius with three copies, even/odd split = hyperbolic rotation with the fold as doubling, sampling polygon = Eisenstein segment with the ruler above it")
    print(f"(4) row at a vertex = chord^n with n half-angles; DFT of the row = cos^n; de Moivre-Laplace error at 256: {claim_4():.2e}")
    print(f"runtime {time.time() - t0:.1f} s. The prize is not proved.")

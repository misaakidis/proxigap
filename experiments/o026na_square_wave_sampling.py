"""o026na -- square-wave sampling of the certificate: modulo 2 every frequency aliases to DC, the AC information is carried by square
waves (the binary digits), a tie is read by its square-wave moments, the sine is the quadrature square wave (the cosine XOR the carry),
every carry factors over the fibre of the fold above it, and the cube law is the digit-multiplicativity of the opening function's
Mahler expansion (framework note section 191).

Conventions of o026gi / o026mx: level n, clock 2n, zeta = zeta_2n, pair {a, a + n/2} at position y, a = 4y + 1, singles r, the opening
function phi(y) = the five-point cosine Vandermonde of r + {a, a + n/2}, tie set T, its order k = ord_(1+z) T (section 190).

Claims.
  (1) [P] Carries factor over fibres.  For a root of unity w on the fold tower, 1 - w = prod (1 - x) over the points x folding onto w
      (x^(2^j) = w), so the depth of a carry is the number of its roots.  The sine carry 1 - i has the chiral points as roots, its mirror
      1 + i the anti-chiral points, and 2 = (1 - i)(1 + i) the whole circle.  Checked exactly at levels 32 and 64, with the nodes zeta_8,
      zeta_16.
  (2) [P] DC and the aliasing cascade.  Every 2-power root of unity is 1 modulo pi (all frequencies alias to DC modulo 2); a frequency a
      separates from DC at depth 2^v2(a).  The fold (decimation by 2) sends the Nyquist frequency -1 (the lift) to DC, and the quarter band
      +-i to Nyquist and then to DC.  Every chiral point is a root of t^(n/2) - i: x^(n/2) = i, and -i for anti-chiral points.
  (3) [P] Square-wave moments.  t^y = sum_j C(y, j) (1 + t)^j and Lucas give T(t) = sum_j m_j (1 + t)^j with
      m_j = #{y in T : bits(j) subset of bits(y)} mod 2, the moment of T against the product of the square waves bit_s(y), s in bits(j).
      So the order k of a tie set is its first odd square-wave moment; the DC moment m_0 = |T| mod 2 is the parity law.  Checked on 1,200
      random sets.
  (4) [P] The sine is the quadrature square wave.  bit_s(y + 2^(s-1)) = y_s XOR y_(s-1): a square wave shifted by a quarter period is the
      wave XOR the carry from the digit below (the Gray code).  At the top, the sign of ix is the sign of x XOR the quarter-turn bit.  In
      value, theta - eta = (i - 1)(x + i/x) has depth exactly n/2 + 2, and after one fold the sine is minus the cosine,
      eta((ix)^2) = -eta(x^2).  Checked for chiral and anti-chiral points at 64 and 128.
  (5) [P] The sampling formula.  Modulo one turn the Mahler coefficients of any function are Lucas cube sums,
          a_j = Delta^j phi(y0) = sum_i (-1)^(j-i) C(j, i) phi(y0 + i)  ==  sum_(i subset j) phi(y0 + i),
      because C(j, i) is odd iff i is a sub-mask of j and an even binomial costs a turn.  So, for a tie set based at y0, the tie is
      sum_j m_j(T - y0) a_j modulo one turn: each odd square-wave moment contributes the cube sum along its digits.  Checked exactly on the
      Mahler coefficients of the opening function for random singles at 128.
  (6) [T] The cube law in Mahler form.  On the tied digits (single moves that tie with the cheapest position), v(a_j) - v(a_0) is additive
      over the bits of j: the opening function is multiplicative over binary digits to the depth that matters (section 188's K close to 1).
      Additive on all 318 tied-digit indices for 55 random triples of singles at 128 and 256 (scratch mahler2.py); three depth profiles
      occur, set by the closeness 4 or 8 of the cheapest pair position to the singles, with per-digit costs 12, 16, 28, 32, 64 (the move,
      or twice the move less 4).  Named triples re-checked, one for each of the two main profiles: (0, 0, 28, 32, 64) and
      (0, 12, 16, 32, 64).
  (7) [D] / [C] Readings.  (W*) of M25 (v(G) <= v(fully open piece) + n/2) read through claim 1: past the fully open piece a cancellation
      can absorb at most the mirror half of the fibre, (1 - i)(1 + i) = 2, after which the carry is a factor 2 and belongs to the next
      turn.  The square lemma of section 188 read through Frobenius: a pair is a squared point modulo half a turn, so the cross ratio is a
      square, K(R) = K(H)^2 for the closed opening R = z H(z)^2 (proxigap-0f, section 192), and ord(K - 1) >= 2 S' (the bigger move); the
      sharp margin S' - f_s = 1 comes from S' = 2S and f_s = 2S - 1 with an odd number of midpoints (not, as first guessed here, from two
      cancelled increments).
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026mx_tie_polynomial import order_and_unit  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def opening_function(C, n, r):
    def phi(y):
        a = (4 * y + 1) % (2 * n)
        pts = r + [a, (a + n // 2) % (2 * n)]
        eta = [C.add(C.mono(x), C.mono(-x)) for x in pts]
        vd = C.mono(0)
        for i, j in itertools.combinations(range(5), 2):
            vd = C.mul(vd, C.sub(eta[i], eta[j]))
        return vd
    return phi


if __name__ == "__main__":
    t0 = time.time()
    # (1) carries factor over fibres; (2) chiral points are the roots of t^(n/2) - i
    for n in (32, 64):
        C = Cyc(n)
        one, I = C.mono(0), C.mono(n // 2)

        def prod(bs):
            p = one
            for b in bs:
                p = C.mul(p, C.sub(one, C.mono(b)))
            return p
        assert prod(range(1, 2 * n, 4)) == C.sub(one, I) and prod(range(3, 2 * n, 4)) == C.add(one, I)
        assert prod(range(1, 2 * n, 2)) == C.scal(2, one)
        for k in (3, 4):
            m = 2 * n // 2 ** k
            fib = [b for b in range(2 * n) if (b * m) % (2 * n) == m]
            assert prod(fib) == C.sub(one, C.mono(m)) and C.val(prod(fib)) == len(fib)
        assert all(C.mono((b * n // 2) % (2 * n)) == (I if b % 4 == 1 else C.mono(3 * n // 2)) for b in range(1, 2 * n, 2))
    print(f"(1),(2) 1 - i, 1 + i, 2 and 1 - zeta_8, 1 - zeta_16 are products over their fibres; x^(n/2) = +-i by chirality [{time.time() - t0:.0f} s]")
    # (3) square-wave moments
    random.seed(3)
    for M in (8, 16, 32, 64):
        for _ in range(300):
            T = random.sample(range(M), random.randrange(1, M))
            k, _ = order_and_unit(T, M)
            assert k == next(j for j in range(M) if sum(1 for y in T if (y & j) == j) % 2)
    print(f"(3) the order of a tie set is its first odd square-wave moment, on 1,200 random sets [{time.time() - t0:.0f} s]")
    # (4) quadrature: Gray code, sine - cosine depth, folded sine
    assert all(((y + 2 ** (s - 1)) >> s & 1) == ((y >> s & 1) ^ (y >> (s - 1) & 1)) for y in range(1024) for s in range(1, 9))
    for n in (64, 128):
        C = Cyc(n)
        for a in (1, 5, 13, 29, 3, 7):
            x, xi = C.mono(a), C.mono(-a)
            eta, theta = C.add(x, xi), C.mul(C.mono(n // 2), C.sub(x, xi))
            assert C.val(C.sub(theta, eta)) == n // 2 + 2
            assert C.add(C.mono(2 * a + n), C.mono(-(2 * a + n))) == C.scal(-1, C.add(C.mono(2 * a), C.mono(-2 * a)))
    print(f"(4) quadrature = in-phase XOR carry; v(theta - eta) = n/2 + 2; the folded sine is minus the folded cosine [{time.time() - t0:.0f} s]")
    # (5), (6) Mahler coefficients = Lucas cube sums; additivity on the tied digits
    seen_profiles = set()
    add_tot = 0
    for n, rs in ((128, ([65, 45, 17], [13, 5, 1], [57, 17, 73])), (256, ([69, 245, 81],))):
        C = Cyc(n)
        for r in rs:
            phi = opening_function(C, n, r)
            allv = [(C.val(phi(y)) if any(phi(y)) else 10 ** 9, y) for y in range(n // 4)]
            v0, y0 = min(allv)
            J = 32
            vals = [phi(y0 + y) for y in range(J)]
            rel = []
            for j in range(J):
                s, cube = [0] * n, [0] * n
                for i in range(j + 1):
                    s = C.add(s, C.scal((-1) ** (j - i) * comb(j, i), vals[i]))
                    if i & j == i:
                        cube = C.add(cube, vals[i])
                d = C.sub(s, cube)
                assert (not any(d)) or C.val(d) >= v0 + n
                rel.append(C.val(s) - v0)
            tied = [s for s in range(5) if rel[2 ** s] > 0]
            for j in range(1, J):
                bits = [s for s in range(5) if j >> s & 1]
                if len(bits) >= 2 and all(s in tied for s in bits):
                    assert rel[j] == sum(rel[2 ** s] for s in bits), (r, j, rel)
                    add_tot += 1
            seen_profiles.add(tuple(rel[2 ** s] for s in range(5)))
            print(f"    n = {n}, r = {r}: cheapest position {y0}; per-digit costs {[rel[2 ** s] for s in range(5)]}; additive on tied digits [{time.time() - t0:.0f} s]")
    assert len(seen_profiles) >= 2
    print(f"(5),(6) Mahler coefficients are Lucas cube sums modulo one turn; additive over tied digits on {add_tot} indices [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

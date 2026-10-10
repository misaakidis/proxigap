"""o026hb -- the fold series of tangent and cotangent (framework section 62).

One rung:  tan t = cot t - 2 cot 2t.  Telescoped over the rungs:  cot t = sum_{j<L} 2^j tan(2^j t) + 2^L cot(2^L t).
Claims.
  (1) [P] classical / [T] exact: for a chiral angle t = k pi/n (k odd, n = 2^M) the series terminates one rung below the horizon, because
          2^{M-1} t = k pi/2 is a zero of the cotangent:  cot(k pi/n) = sum_{j=0}^{M-2} 2^j tan(2^j k pi/n).  In Z[zeta_{2n}] with x = zeta^k,
          eta(x) = x + 1/x, xi(x) = x - 1/x, cot = i eta/xi, tan = -i xi/eta and the j-th fold x^{2^j}, the identity reads
          eta_0 prod_j eta_j = - xi_0 sum_j 2^j xi_j prod_{l != j} eta_l; checked for every chiral k at levels 32 and 64.  Each term is one turn
          deeper than the previous (v(2^j xi_j/eta_j) = j n, since xi and eta of a chiral point have equal depth).
  (2) [T] the signs: tan(2^j k pi/n) > 0 iff bit M-1-j of k is 0, so the signed-binary number with digits sign(tan(2^j t)) equals
          (n/2 - 1) - 2 rev(k), rev the reversal of the M-1 low bits of k read from the top: the fold series reads the frequency's bits in
          bit-reversed order (levels 32 and 128, all chiral k).  Since tan of a chiral point is +-1 to half a turn (section 50), the cotangent
          of a chiral point is this signed-binary number in turns to within half a turn per digit.
  (3) [P] classical / [T]: coefficientwise the fold series is the geometric series 1/(1 - 4^m): with tan t = sum_m t_m t^{2m-1} and
          cot t = 1/t + sum_m c_m t^{2m-1},  c_m = t_m / (1 - 4^m)  (t_m = (-1)^{m-1} 4^m (4^m - 1) B_{2m}/(2m)!, c_m = (-1)^m 4^m B_{2m}/(2m)!),
          checked for m <= 12 with exact Bernoulli numbers.  2-adically sum_j 4^{mj} converges to 1/(1 - 4^m) and the infinite series removes
          the pole: cot t - 1/t = sum_{j>=0} 2^j tan(2^j t); archimedean the series is formal and the truncation leaves the pole term.
  (4) [P]/[T] the same one-rung identity in the fold plane with its own -1 = d = zeta_{n/2}: for a vector T + zeta_n D (angle phi, tan phi = D/T),
          the doubled vector (T + zeta_n D)^2 = (T^2 + d D^2) + zeta_n (2TD) has cot 2phi = (T^2 + d D^2)/(2TD), and
          cot phi - 2 cot 2phi = -d tan phi exactly (random vectors at levels 32, 64, cross-multiplied in Z[zeta]).  Hence
          cot phi = -d sum_{j<L} 2^j tan(2^j phi) + 2^L cot(2^L phi), and a right angle (accident, cot phi = 0) doubles to the pole of the cotangent.
Runtime: seconds.
"""
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def claim_1():
    for n in (32, 64):
        C = Cyc(n)
        M = n.bit_length() - 1
        for k in range(1, 2 * n, 4):
            pts = [(2 ** j * k) for j in range(M - 1)]
            eta = [C.add(C.mono(p), C.mono(-p)) for p in pts]
            xi = [C.sub(C.mono(p), C.mono(-p)) for p in pts]
            lhs = eta[0]
            for e in eta:
                lhs = C.mul(lhs, e)
            rhs = [0] * n
            for j in range(M - 1):
                t = C.scal(2 ** j, xi[j])
                for l in range(M - 1):
                    if l != j:
                        t = C.mul(t, eta[l])
                rhs = C.add(rhs, t)
            assert lhs == C.scal(-1, C.mul(xi[0], rhs)), (n, k)
            assert [j * n + C.val(xi[j]) - C.val(eta[j]) for j in range(M - 1)] == [j * n for j in range(M - 1)], (n, k)


def claim_2():
    for n in (32, 128):
        M = n.bit_length() - 1
        for k in range(1, 2 * n, 4):
            th = k * math.pi / n
            s = sum(2 ** j * math.tan(2 ** j * th) for j in range(M - 1))
            assert abs(s - 1 / math.tan(th)) < 1e-9 * max(1, abs(s)), (n, k)
            signs = [1 if math.tan(2 ** j * th) > 0 else -1 for j in range(M - 1)]
            bits = [(k >> (M - 1 - j)) & 1 for j in range(M - 1)]
            assert signs == [1 - 2 * b for b in bits], (n, k)
            rev = sum(b << j for j, b in enumerate(bits))
            assert sum(d * 2 ** j for j, d in enumerate(signs)) == (n // 2 - 1) - 2 * rev, (n, k)


def bernoulli(N):
    B = [Fraction(0)] * (N + 1)
    B[0] = Fraction(1)
    for m in range(1, N + 1):
        B[m] = -sum(Fraction(math.comb(m + 1, j)) * B[j] for j in range(m)) / (m + 1)
    return B


def claim_3():
    B = bernoulli(24)
    for m in range(1, 13):
        t_m = (-1) ** (m - 1) * Fraction(4 ** m * (4 ** m - 1)) * B[2 * m] / math.factorial(2 * m)
        c_m = (-1) ** m * Fraction(4 ** m) * B[2 * m] / math.factorial(2 * m)
        assert c_m == t_m / (1 - 4 ** m), m


def claim_4():
    rng = random.Random(2)
    for n in (32, 64):
        C = Cyc(n)
        d = C.mono(4)
        for _ in range(10):
            T = [rng.randint(-3, 3) if e % 4 == 0 else 0 for e in range(n)]   # T, D in K = Q(zeta_{n/2})
            D = [rng.randint(-3, 3) if e % 4 == 0 else 0 for e in range(n)]
            if C.val(T) is None or C.val(D) is None:
                continue
            # cot phi - 2 cot 2phi = -d tan phi  <=>  T/D - (T^2 + d D^2)/(T D) = -d D/T  <=>  T^2 - (T^2 + d D^2) = -d D^2
            num = C.sub(C.mul(T, T), C.add(C.mul(T, T), C.mul(d, C.mul(D, D))))
            assert num == C.scal(-1, C.mul(d, C.mul(D, D)))
            # the doubled vector
            v = C.add(T, C.mul(C.mono(2), D))
            v2 = C.mul(v, v)
            even = [v2[e] if e % 4 == 0 else 0 for e in range(n)]
            odd = C.mul([v2[e] if e % 4 == 2 else 0 for e in range(n)], C.mono(2 * n - 2))
            assert even == C.add(C.mul(T, T), C.mul(d, C.mul(D, D))) and odd == C.scal(2, C.mul(T, D))


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) cot(k pi/n) = sum_{j<M-1} 2^j tan(2^j k pi/n) exactly in Z[zeta] for all chiral k at levels 32, 64; terms one turn apart")
    claim_2()
    print("(2) signs of the terms = bits of k from the top; signed-binary value (n/2 - 1) - 2 rev(k) at levels 32, 128")
    claim_3()
    print("(3) cot coefficients = tan coefficients / (1 - 4^m), m <= 12")
    claim_4()
    print("(4) fold-plane rung identity cot phi - 2 cot 2phi = -d tan phi exact; doubling the vector doubles the angle")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

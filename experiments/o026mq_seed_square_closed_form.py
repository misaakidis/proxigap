"""o026mq -- the closed form of the certificate's seed square: X = xbar_a xbar_b eta_a eta_b q1(folded five-point set) (framework section 184).

Setting (section 183).  Over GF(2^31) a seed is a double coincidence; with the pairs pulled apart by nilpotents (x_a, x_a + e1, x_b, x_b + e2,
three singles) the e1 e2 coefficient of the carry-free certificate F = D(q1 q2) is C = delta^2 X^2, delta = x_a + x_b.

Claims.
  (1) [T] for a fixed pair, X is a symmetric polynomial in the singles' cosine letters with exactly four terms,
          X = alpha s3 + beta s2 + gamma s1 s3 + eps s1 s2 (s_k the elementary symmetric functions of the singles' eta); it does not see the
          singles' conjugate weights (x -> 1/x leaves X unchanged).
  (2) [T] the coefficients are Laurent polynomials in the pair points with F_2 coefficients:
              eps = xbar_a xbar_b (eta_a eta_b)^2,   gamma = xbar_a xbar_b eta_a eta_b (eta_a + eta_b),   beta = eps (eta_a + eta_b),
              alpha = xbar_a xbar_b eta_a eta_b (eta_a^2 + eta_a eta_b + eta_b^2).
  (3) [P] (algebra from (2)) with the folded five-point set {eta_a, eta_b, singles} (each pair collapsed to one point), e1 e4 + e5 =
          (eta_a + eta_b + s1)(eta_a eta_b s2 + (eta_a + eta_b) s3) + eta_a eta_b s3 equals the bracket of (1), so
              X = xbar_a xbar_b eta_a eta_b q1^(5)(folded set),   q1^(5) = e1 e4 + e5,
          and the seed's mixed term is C = delta^2 (xbar_a xbar_b eta_a eta_b)^2 (q1^(5))^2: the square of the carry-free Pell coordinate q1 of the
          five-point configuration obtained by collapsing each pair, times explicit pair factors.  Checked directly on 40 random seeds.
Runtime: seconds.
"""
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026mp_seed_square import DEG, E1, E2, D_, cert_d, dadd, inv, mul, pw  # noqa: E402


def sqrt(a):
    return pw(a, 1 << (DEG - 1))


def eta(x):
    return x ^ inv(x)


def X(xa, xb, s):
    xs = [D_(xa), dadd(D_(xa), {E1: 1}), D_(xb), dadd(D_(xb), {E2: 1})] + [D_(t) for t in s]
    C = cert_d(xs).get(E1 | E2, 0)
    return mul(sqrt(C), inv(xa ^ xb))


def esym(vals):
    N = len(vals)
    e = [1] + [0] * N
    for v in vals:
        for r in range(N, 0, -1):
            e[r] ^= mul(v, e[r - 1])
    return e


def run():
    rng = random.Random(42)
    R = lambda: rng.randrange(2, 1 << DEG)
    for _ in range(40):
        xa, xb = R(), R()
        s = [R() for _ in range(3)]
        ea, eb = eta(xa), eta(xb)
        w = mul(mul(inv(xa), inv(xb)), mul(ea, eb))
        e5 = esym([ea, eb] + [eta(t) for t in s])
        q15 = mul(e5[1], e5[4]) ^ e5[5]
        assert X(xa, xb, s) == mul(w, q15)
        sv = esym([eta(t) for t in s])
        s1, s2, s3 = sv[1], sv[2], sv[3]
        P, Sm = mul(ea, eb), ea ^ eb
        bracket = mul(mul(Sm, Sm) ^ P, s3) ^ mul(mul(P, Sm), s2) ^ mul(mul(Sm, s1), s3) ^ mul(mul(P, s1), s2)
        assert bracket == q15
        assert X(xa, xb, [inv(s[0])] + s[1:]) == X(xa, xb, s)
    return 40


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1)-(3) X = xbar_a xbar_b eta_a eta_b q1(folded five-point set) on {run()} random seeds; the four-term form and the singles' weight-blindness hold")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

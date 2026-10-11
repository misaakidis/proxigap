"""o026mi -- the carry-free octave law: the fold halves the quarter-turn twist, F(X^2) = I^N (A + I B)^2, so the excess drops by
min(delta, n) - min(delta, n/2), between 0 and n/2 (framework section 179).

Model (sections 156, 165, 174, 177).  F_2[[pi]], x = 1 + pi, I = i = 1 + pi^(n/2).  With the Pell collapse q1 = e1 e_(N-1) + e_N,
q2 = e3 e_(N-1) + e2 e_N (cosine alphabet eta) and D = sum_c xbar_c d/d eta_c, put A = q2 Dq1 and B = q1 Dq2 (the two product-rule halves).

Claims.
  (1) [P] F(X) = I^N (A + I^2 B)  (section 177).
  (2) [P] the fold halves the twist: F(X^2) = I^N (A + I B)^2.  Proof: at the squared points eta -> eta^2 and xbar -> xbar^2 (characteristic 2),
          every polynomial P over F_2 has P(eta^2) = P(eta)^2, and the derivative at the squared configuration is
          sum_c xbar_c^2 (dP/d eta_c)(eta^2) = (sum_c xbar_c dP/d eta_c (eta))^2 = (DP)^2; so A and B are squared while I is not (the quarter-turn
          constant is the same element at both levels), and A^2 + I^2 B^2 = (A + I B)^2.
  (3) [P] the octave law in carry-free form.  With delta = ord(A + B) - ord(B) (the product-rule cancellation; the halves always tie, section
          177) and ord(I - 1) = n/2, ord(I^2 - 1) = n:  excess(X) - excess(X^2) = min(delta, n) - min(delta, n/2) in own units (the floors agree),
          off the two ties delta = n/2 and delta = n.  So 0 <= excess(X) - excess(X^2) <= n/2: the fold can hide at most half a turn of excess,
          and conserves it exactly when delta < n/2.  At delta = n/2 the folded certificate can be deeper; at delta = n the certificate itself can
          be deeper than one turn beyond its halves.
  (4) [T] (1)-(3) exact on 480 random seven-point configurations with lifts at levels 64, 128, 256 (no ties met).
  (5) [P] everything is a square.  For a chiral point, eta = x^-k (x^k + 1)^2 = x sigma^2 and xbar = x^-k = x tau^2 (k odd), so every homogeneous
          polynomial of degree d over F_2 in the alphabet is x^d times a square; hence q1 q2, A, B, A + B = D(q1 q2) and F0 = A + I^2 B are perfect
          squares in F_2[[pi]], and F(X) = I^N (sqrt A + I sqrt B)^2: the certificate has an exact square root, the carry-free unfolding by one
          level.  (A test of "q1 q2 near a square" is therefore degenerate.)  Checked on the same 480 configurations.
Runtime: about 1 min.
"""
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026mc_octave_frobenius_twist as tw  # noqa: E402
import o026mg_octave_product_rule as pr  # noqa: E402

sw = pr.sw


def run():
    clmul, xpow, order = sw.clmul, sw.xpow, sw.order
    out = {}
    for n, trials in ((64, 150), (128, 250), (256, 80)):
        I = xpow(n // 2)
        I2 = clmul(I, I)
        IN = xpow(7 * n // 2)
        rng = random.Random(n + 13)
        conserved = dropped = 0
        maxdrop = 0
        for _ in range(trials):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            q1, q2, Dq1, Dq2 = pr.pieces(ks)
            A, B = clmul(q2, Dq1), clmul(q1, Dq2)
            half = A ^ clmul(I, B)
            assert tw.F(ks, I) == clmul(IN, A ^ clmul(I2, B))
            assert tw.F([2 * k for k in ks], I) == clmul(IN, clmul(half, half))
            even = int("01" * 450, 2)
            for val in (clmul(q1, q2), A, B, A ^ B, A ^ clmul(I2, B)):
                assert val & ~even == 0, "a perfect square (no odd powers of pi)"
            delta = order(A ^ B) - order(B) if A ^ B else 10 ** 6
            assert delta not in (n // 2, n)
            drop = order(A ^ clmul(I2, B)) - order(half)
            assert drop == min(delta, n) - min(delta, n // 2) and 0 <= drop <= n // 2
            if drop == 0:
                conserved += 1
            else:
                dropped += 1
                maxdrop = max(maxdrop, drop)
        out[n] = (trials, conserved, dropped, maxdrop)
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    res = run()
    print(f"(1)-(4) F(X^2) = I^N (A + I B)^2 exact; drop = min(delta, n) - min(delta, n/2) in [0, n/2]; "
          f"(samples, conserved, dropped, max drop) by level: {res}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")

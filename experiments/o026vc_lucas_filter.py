#!/usr/bin/env python3
"""
o026vc — the 2-adic leading-term (Lucas) filter on DFT minors is a dead end for the sporadic count; two closed forms (round note §195;
computation by lane C, scripts in notes/o026_scripts/pidesc_20261020/).

Runtime: about 10 s.

Claims.
(1) [P] (NS1003 §77-§79, recalled) For a square DFT minor M = det[zeta^{r x}]_{r in R, x in T} on mu_N, N = 2^k, pi = 1 - zeta:
    M = +-V(zeta^T) s_{lambda(R)}(zeta^T), v_pi V(zeta^S) = nu(S) = sum_{x<y} 2^{v_2(y-x)}, and s_{lambda(R)} reduces mod pi to the Weyl dimension
    dim lambda_R = det[C(r_i, j)]; so v_pi(M) >= max(nu(R), nu(T)), with equality to nu(T) iff R is balanced at every 2-adic scale
    (Alexeev-Cahill-Mixon) and to nu(R) iff T is.
(2) [P] New closed form: for R = [0, t+2) minus {alpha, alpha + delta}, dim lambda_R = delta C(t+1, alpha) C(t+1, alpha+delta) / (t+1).  Checked
    by exact integer determinants for t <= 14, every alpha, delta.  At t = N/2 - 2 with delta in {2, 4} it is even (N = 16, 32, 64), so the row
    side never certifies a margin-2 monomial window there.
(3) [P] New closed form: the number of balanced t-subsets of Z/2^k is B(2^k, t) = 2^{sum_{j<k} o_j(t)}, o_j(t) = (t mod 2^j) if bit j of t is
    0 and 2^j - (t mod 2^j) if it is 1 (a factor 2 at each node of the binary tree with odd count).  Checked by brute force at N = 16, every t.
    At t = N/2 - 2: B = 2^{N/2 + 2k - 6}: 1024 of 8008 at N = 16, 2^20 of 2^28.8 at N = 32, 2^138 of 2^251.6 at N = 256, so the bound
    |zeros| <= C(N, t) - B the filter gives is worthless.
(4) [T] (lane C scratch runs, scripts committed) The descent through all log N levels (Frenkel's argument with exact/lower-bound
    bookkeeping) certifies 23.55 % of the 873 376 nonzero minors at N = 16 (all t, delta in {2, 4}, every alpha) against 23.44 % for the
    depth-0 balance test; at N = 32, t = 14, 4000 samples per window, it certifies 6 sets at every depth, all balanced.  The minimal Laplace
    terms cancel in pairs at every level, so the next step needs the residues of units mod pi^2.  Recorded as a dead end for bounding
    the sporadic count from the first-order 2-adic term.

The prize is not proved.
"""
import itertools
import math
from fractions import Fraction


def det_int(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f:
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return int(d)


def weyl_dim(R):
    R = sorted(R)
    return abs(det_int([[math.comb(r, j) for j in range(len(R))] for r in R]))


def check_dim_formula():
    n = 0
    for t in range(1, 15):
        for alpha in range(t + 2):
            for delta in range(1, t + 2 - alpha):
                R = [r for r in range(t + 2) if r not in (alpha, alpha + delta)]
                got = weyl_dim(R)
                pred = Fraction(delta * math.comb(t + 1, alpha) * math.comb(t + 1, alpha + delta), t + 1)
                assert pred.denominator == 1 and got == pred, (t, alpha, delta, got, pred)
                n += 1
    return n


def balanced(S, N):
    d = 2
    while d <= N:
        cnt = [0] * d
        for x in S:
            cnt[x % d] += 1
        lo, hi = len(S) // d, -(-len(S) // d)
        if any(c not in (lo, hi) for c in cnt):
            return False
        d *= 2
    return True


def B_formula(N, t):
    k = N.bit_length() - 1
    tot = 0
    for j in range(k):
        r = t % (2 ** j)
        tot += r if not (t >> j) & 1 else 2 ** j - r
    return 2 ** tot


def main():
    print("(2) dim lambda_R = delta C(t+1,alpha) C(t+1,alpha+delta)/(t+1): %d (t, alpha, delta) checked exactly" % check_dim_formula())
    for N in (16, 32, 64):
        t = N // 2 - 2
        for delta in (2, 4):
            for alpha in range(t + 2 - delta):
                assert (delta * math.comb(t + 1, alpha) * math.comb(t + 1, alpha + delta) // (t + 1)) % 2 == 0
    print("    even at t = N/2 - 2, delta in {2, 4}, N = 16, 32, 64: the row side never certifies")
    N = 16
    for t in range(N + 1):
        bf = sum(1 for S in itertools.combinations(range(N), t) if balanced(S, N))
        assert bf == B_formula(N, t), (t, bf, B_formula(N, t))
    print("(3) B(16, t) = 2^{sum o_j(t)} matches brute force for every t")
    for N, k, expect in ((16, 4, 10), (32, 5, 20), (256, 8, 138)):
        b = B_formula(N, N // 2 - 2)
        assert b == 2 ** (N // 2 + 2 * k - 6) == 2 ** expect
        print("    N=%d, t=N/2-2: B = 2^%d of C(N,t) = 2^%.1f" % (N, expect, math.log2(math.comb(N, N // 2 - 2))))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
r"""BALL + ONE: transversality measured EXACTLY against a solvable background.

SETUP.  Gap = a set K of frequencies; by Theorem T the condition p_k(A) = 0 with
k = 2^t k' (k' odd) says  hat v_t(k') = 0,  v_t = fold^t(1_A).

BACKGROUND (exactly solvable).  K = ball_s = {nonzero multiples of 2^s} forces
v_s CONSTANT = c, i.e. A meets every mu_M-coset (M = 2^s) in exactly c points:
    N(ball_s) = sum_c C(M, c)^N,   N = n/M.

PERTURBATION.  Add ONE frequency k with v_2(k) = t < s (not already in the ball).
With A = union_i w^i B_i over the N cosets,
    p_k(A) = sum_i w^{ik} m_k(B_i),      m_k(B) = sum_{j in B} (w^{Nk})^j,
so a DP over cosets with state in F_p gives the ENTIRE DISTRIBUTION of p_k(A)
over the background -- exact counts of order 10^13-10^16, far beyond census.

THE COMPLETE p-FREE FAMILY (corrected this round).  The condition reads
sum_{y in mu_m} v_t(y) y^{k'} = 0, m = n/2^t, k' odd.  Since k' is invertible mod
m, y -> y^{k'} permutes mu_m; and over Z, sum_y f(y) y = 0 with f integral forces
f(y) = f(-y) (write in the basis 1..zeta^{m/2-1}, using zeta^{m/2} = -1).  So the
char-0 solutions are EXACTLY  v_t symmetric  -- not merely the coset-unions I
counted in the first draft of this script (that undercounted for t >= 1).  Hence
    structured = sum_{u} ( [x^u] f(x)^q )^N,   f(x) = sum_a C(2^t,a)^2 x^a,
    q = 2^{s-t-1} antipodal pairs per fold^{s-t}-fibre.

WHAT IS MEASURED (assumption-free).  count(0) - structured  =  the accidental
population, against  mean_{v != 0} count(v)  = the empirical null from the SAME
distribution.  Ratio 1 means the non-structured configurations hit 0 exactly as
often as any other value: transversality, exactly.  Deviations are the signal.

PRE-REGISTERED (before running the corrected version): I expect ratio ~ 1 for odd
k, and per the degeneracy-profile conjecture (WHAT_IS_HARD sec 4) I expect
LOW-order (high-v_2) additions to show a large accidental EXCESS.
"""
import math
from collections import defaultdict


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w


def moment_dist(M, base, p):
    """dist[c][v] = #{B subset {0..M-1} : |B| = c, sum_{j in B} base^j = v mod p}."""
    dist = [defaultdict(int) for _ in range(M + 1)]
    dist[0][0] = 1
    for j in range(M):
        val = pow(base, j, p)
        for c in range(min(j, M - 1), -1, -1):
            if not dist[c]:
                continue
            tgt = dist[c + 1]
            for v, cnt in dist[c].items():
                tgt[(v + val) % p] += cnt
    return dist


def full_distribution(n, s, p, w, k):
    """Exact distribution of p_k(A) over {A : v_s constant} (A = empty included)."""
    M, N = 1 << s, n >> s
    dist = moment_dist(M, pow(w, (N * k) % (p - 1), p), p)
    total = [0] * p
    for c in range(M + 1):
        alph = dist[c]
        if not alph:
            continue
        states = [0] * p
        states[0] = 1
        for i in range(N):
            mult = pow(w, (i * k) % (p - 1), p)
            new = [0] * p
            for v, cnt in alph.items():
                sh = (mult * v) % p
                for st in range(p):
                    x = states[st]
                    if x:
                        y = st + sh
                        new[y - p if y >= p else y] += x * cnt
            states = new
        for v in range(p):
            total[v] += states[v]
    return total


def structured(t, s, N):
    """Complete char-0 family: v_t symmetric, fold^{s-t}(v_t) constant."""
    q = 1 << (s - t - 1)
    f = [math.comb(1 << t, a) ** 2 for a in range((1 << t) + 1)]
    g = [1]
    for _ in range(q):
        h = [0] * (len(g) + len(f) - 1)
        for i, gi in enumerate(g):
            if gi:
                for j, fj in enumerate(f):
                    h[i + j] += gi * fj
        g = h
    return sum(u ** N for u in g)


def run(n, cells):
    b = n.bit_length() - 1
    print("=" * 118)
    print(f"n = {n} = 2^{b}:  gap = ball_s U {{k}} -- full exact distribution of p_k over the"
          f" solvable background")
    print("=" * 118)
    print(f"  {'p':>6} {'s':>2} {'N':>3} {'k':>3} {'ord k':>6} {'N(ball)':>20} {'count(0)':>18}"
          f" {'structured':>16} {'accidental':>17} {'mean v!=0':>16} {'acc/mean':>8} {'max/mean':>8}")
    for (p, s, ks) in cells:
        w = gen(p, n)
        M, N = 1 << s, n >> s
        for k in ks:
            t = (k & -k).bit_length() - 1
            assert t < s, "k must not lie in the ball"
            d = full_distribution(n, s, p, w, k)
            nb = sum(d)
            stru = structured(t, s, N)
            acc = d[0] - stru
            rest = nb - d[0]
            mean = rest / (p - 1)
            mx = max(d[1:])
            print(f"  {p:>6} {s:>2} {N:>3} {k:>3} {n >> t:>6} {nb:>20} {d[0]:>18}"
                  f" {stru:>16} {acc:>17} {mean:>16.1f} {acc / mean:>8.3f} {mx / mean:>8.3f}")


def main():
    run(64, [
        (193, 1, [1]),
        (193, 2, [1, 2]),
        (193, 3, [1, 2, 4]),
        (193, 4, [1, 2, 4, 8]),
        (641, 1, [1]),
        (641, 2, [1, 2]),
        (641, 3, [1, 2, 4]),
        (12289, 1, [1]),
        (12289, 2, [1, 2]),
    ])
    run(128, [
        (257, 1, [1]),
        (257, 2, [1, 2]),
        (257, 3, [1, 2, 4]),
        (769, 2, [1, 2]),
        (12289, 1, [1]),
    ])
    print("\n  accidental = count(0) - structured;  mean = (N(ball) - count(0))/(p-1) is the")
    print("  EMPIRICAL null taken from the same distribution (no modelling assumption).")
    print("  ratio 1.000 = the non-structured configurations hit 0 exactly as often as any")
    print("  other value.  max/mean measures how flat the rest of the distribution is.")


if __name__ == "__main__":
    main()

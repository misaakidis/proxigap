#!/usr/bin/env python3
r"""O026fm -- THE EVEN HALF AS ONE NUMBER: Psi := (kappa a)^+ - Lambda_sigma on the n-gon, exact 2-adic valuations.  The
even half of the reflection-class certificate equation at level 4 is Psi = 0; Psi is never zero on any configuration tested, its
valuation obeys v(Psi) = v(Vd(sigma)) - 2 v(Lambda_y) for five unpaired pairs and no tree law for seven; coincident configurations
have Psi divisible by 8 or 16, far smaller than spread ones   [P] + [T] + [M].

Draft notes/lanes/drafts/DRAFT_refl4_20261002.md, sections 12-16.  Runtime ~5 s.  Exact arithmetic in Z[t]/(t^n + 1); valuations
in pi = t - 1 units (v(2) = n) from the canonical pi-expansion, whose terms have distinct valuations, so the minimum is exact.

Setting.  t = zeta_{2n}; unpaired points sigma_i = t^{k_i}, k_i = 1 mod 4, distinct Klein orbits (k_i distinct mod n);
y_i = sigma_i + 1/sigma_i; e_k = e_k(y); m = (n_1 - 1)/2; a = sum_j 2^{m-j} e_{2j}; b = -sum_j 2^{m-j} e_{2j+1}; Q_1 = e_1 a + b;
s_21 = e_1 e_2 - e_3; F = kappa a = s_21 a / Q_1; tau: t -> t^{1+n/2} (tau^2 = (t -> -t), so tau has order 4 on odd elements and
tau(s_21 a tau Q_1) != tau(s_21 a) Q_1 -- the sign that matters below);  F^+ = (F + tau F)/2 = (s_21 a tauQ_1 + tau(s_21 a) Q_1)/(2 Q_1 tauQ_1);
Lambda_sigma = |sum sigma_i|^2 - 1;  Lambda_y = e_1(y) e_1(1/y) - 1;  Vd(sigma) = prod_{i<l} (sigma_i - sigma_l).

 (a) [T] FIVE PAIRS, 32-gon, all 896 configurations:  v(Psi) = v(Vd(sigma)) - 2 v(Lambda_y)  (equivalently section 4's law for G,
     since G = -2 Q_1 tauQ_1 Psi and v(Q_1) = 2 n_1 + v(Lambda_y) there);  v(Psi) in {8, 24, 32}.  Also on 60 samples at n = 64.
 (b) [T] SEVEN PAIRS, 32-gon, all 512 configurations: v(Psi) = 16.
 (c) [T] NO TREE LAW FOR SEVEN: on the 64-gon the configurations [65,121,53,25,113,37,61] and [117,1,45,81,73,13,121] have the
     same multiset of pairwise tree levels v_2(k_i - k_l), the same |d| = 1 (d = imbalance between the classes k = 1, 5 mod 8),
     and v(Psi) = 24 and 8.
 (d) [T] COINCIDENT CONFIGURATIONS: for sigma_1 = ... = sigma_{n_1}, Psi = 16 (c^2 - 64)/(256 - 9 c^2) when n_1 = 5 (c = s + 1/s,
     s = sigma^2), so v(Psi) = 4n; v(Psi) = 3n for n_1 = 7, 9 (n = 32, 64, 128).  Spread configurations have v(Psi) between 8 and
     about 2n: the coincident point cannot serve as the base of an expansion.
 (e) [T] MERGE INVARIANCE: Psi vanishes identically on [1, 1, 1, 1, 1 + n] (an antipodal pair plus three coincident points), as
     the exact invariance F(C u {sigma, -sigma}) = F(C) and Psi_3 = 0 require.
 (f) [M] Psi != 0 and 8 <= v(Psi) < 2n on 240 random admissible configurations (n in {64, 128}, n_1 in {7, 9, 11}).

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import random, itertools, time
from math import comb

def ring(n):
    def mul(f, g):
        h = [0] * n
        for i, a in enumerate(f):
            if a:
                for j, b in enumerate(g):
                    if b:
                        k = i + j
                        if k < n: h[k] += a * b
                        else: h[k - n] -= a * b
        return h
    def add(f, g, s=1): return [a + s * b for a, b in zip(f, g)]
    def mono(k):
        k %= 2 * n; f = [0] * n
        if k < n: f[k] = 1
        else: f[k - n] = -1
        return f
    def scal(f, c): return [c * a for a in f]
    def tau(f):
        h = [0] * n
        for k, a in enumerate(f):
            if a:
                m = (k * (1 + n // 2)) % (2 * n)
                if m < n: h[m] += a
                else: h[m - n] -= a
        return h
    def val(f):
        if not any(f): return None
        best = None
        for j in range(n):
            c = sum(a * comb(k, j) for k, a in enumerate(f) if a and k >= j)
            if c:
                w = j + n * ((c & -c).bit_length() - 1)
                if best is None or w < best: best = w
        return best
    return mul, add, mono, scal, tau, val

def esym(xs, mul, add, n):
    e = [[1] + [0] * (n - 1)]
    for x in xs:
        e = [e[0]] + [add(e[k], mul(e[k - 1], x)) for k in range(1, len(e))] + [mul(e[-1], x)]
    return e

def psi_data(n, ks, R):
    mul, add, mono, scal, tau, val = R
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]
    e = esym(ys, mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b); s21 = add(mul(e[1], e[2]), e[3], -1)
    num = add(mul(mul(s21, a), tau(Q1)), mul(tau(mul(s21, a)), Q1))
    S1 = [0] * n; iS1 = [0] * n
    for k in ks: S1 = add(S1, mono(k)); iS1 = add(iS1, mono(-k))
    one = [1] + [0] * (n - 1)
    Lsig = add(mul(S1, iS1), one, -1)
    den = scal(mul(Q1, tau(Q1)), 2)
    H = add(num, mul(Lsig, den), -1)
    vPsi = None if not any(H) else val(H) - val(den)
    Nl = add(mul(e[1], e[n1 - 1]), e[n1], -1)
    vLy = None if not any(Nl) else val(Nl) - val(e[n1])
    vVd = sum(2 ** (((ks[i] - ks[l]) & -(ks[i] - ks[l])).bit_length() - 1) for i in range(n1) for l in range(i + 1, n1))
    return vPsi, vLy, vVd

def main():
    t0 = time.time()
    # (a), (b): the 32-gon, exhaustive
    n = 32; R = ring(n); labels = [1 + 4 * j for j in range(n // 4)]
    for n1, expect in ((5, None), (7, 16)):
        seen = set(); count = 0
        for labs in itertools.combinations(labels, n1):
            for bits in itertools.product((0, 1), repeat=n1 - 1):
                ks = [labs[0]] + [l + n * bt for l, bt in zip(labs[1:], bits)]
                vPsi, vLy, vVd = psi_data(n, ks, R)
                assert vPsi is not None
                if n1 == 5: assert vPsi == vVd - 2 * vLy, (ks, vPsi, vVd, vLy)
                else: assert vPsi == expect, (ks, vPsi)
                seen.add(vPsi); count += 1
        print(f"(a/b) n=32 n1={n1}: {count} configurations, v(Psi) values {sorted(seen)}")
    assert seen == {16}
    # (a) at n = 64
    n = 64; R = ring(n); labels = [1 + 4 * j for j in range(n // 4)]; rng = random.Random(5)
    for _ in range(60):
        ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, 5)]
        vPsi, vLy, vVd = psi_data(n, ks, R); assert vPsi == vVd - 2 * vLy, ks
    print("(a) n=64 n1=5: 60 samples obey v(Psi) = v(Vd) - 2 v(Lambda_y)")
    # (c)
    A = [65, 121, 53, 25, 113, 37, 61]; B = [117, 1, 45, 81, 73, 13, 121]
    treeA = sorted(((A[i] - A[l]) & -(A[i] - A[l])).bit_length() - 1 for i in range(7) for l in range(i + 1, 7))
    treeB = sorted(((B[i] - B[l]) & -(B[i] - B[l])).bit_length() - 1 for i in range(7) for l in range(i + 1, 7))
    assert treeA == treeB
    assert abs(sum(1 if k % 8 == 1 else -1 for k in A)) == 1 == abs(sum(1 if k % 8 == 1 else -1 for k in B))
    vA = psi_data(n, A, R)[0]; vB = psi_data(n, B, R)[0]
    assert (vA, vB) == (24, 8), (vA, vB)
    print(f"(c) n=64: same tree {treeA} and |d| = 1, v(Psi) = {vA} and {vB}")
    # (d), (e)
    for n in (32, 64, 128):
        R = ring(n)
        assert psi_data(n, [1] * 5, R)[0] == 4 * n and psi_data(n, [1] * 7, R)[0] == 3 * n and psi_data(n, [1] * 9, R)[0] == 3 * n
        assert psi_data(n, [1, 1, 1, 1, 1 + n], R)[0] is None
    print("(d/e) coincident: v(Psi) = 4n (five), 3n (seven, nine); antipodal pair + three coincident: Psi = 0")
    # (f)
    rng = random.Random(11); tested = 0
    for n in (64, 128):
        R = ring(n); labels = [1 + 4 * j for j in range(n // 4)]
        for n1 in (7, 9, 11):
            for _ in range(40):
                ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
                vPsi = psi_data(n, ks, R)[0]
                assert vPsi is not None and 8 <= vPsi < 2 * n, (n, ks, vPsi)
                tested += 1
    print(f"(f) {tested} random configurations: Psi != 0, 8 <= v(Psi) < 2n;  {time.time() - t0:.0f} s")
    print("Nothing here bounds anything at the prize parameters.  The prize is not proved.")

if __name__ == "__main__":
    main()

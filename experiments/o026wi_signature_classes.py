#!/usr/bin/env python3
"""
o026wi — the phase classes of bulks are signature classes of the middle coefficient, at every level; they shrink with the norm of
the signature, the largest ones sitting on one small prime; and the mod-p zero set of the bulk window is the
characteristic-0 zero set plus the signature classes through the prime (round note §225).

Runtime: about 3 min.  numpy, sympy.

Setting.  A bulk is U ⊂ mu_M (M = 2^m) of odd size n = 2k + 1, u = e_k(U), and its phase is u/conj(u) modulo roots of unity (§222).
K = Q(zeta_M).  The signature of a nonzero x in O_K is sig(x) = div(x) - conj(div(x)), the anti-real part of its divisor (§224).

Claims.
(1) [P] Signature theorem.  phase(U) = phase(U') modulo roots of unity iff sig(e_k U) = sig(e_k U').  The completion point
    w = -e_{k+1}(U)/e_k(U) has divisor -sig(e_k U), so w is torsion iff the signature vanishes.  Only primes l ≢ -1 (mod M), l odd, carry
    a signature.  (Proof: the ratio of the two phases is a unit, unimodular at every embedding, hence a root of unity by Kronecker.)
    [T] check: for M = 16, 32, 64 and every odd prime l < 3000, -1 lies in <l> mod M iff l ≡ -1 (mod M).
(1b) [P] Fold law.  Write U = S ⊔ ±sqrt(U'') with U'' ⊂ mu_{M/2}, F_S(y) = H_0(y²) + y·H_1(y²).  Then
    e_k(U) = [z^{floor(k/2)}] F_{U''}(-z)·H_{k mod 2}(z) = c_eps·e_{floor(k/2)}(-U'' ∪ W_eps) with c_0 = 1, c_1 = e_1(S), W_eps the roots of
    H_eps; so sig(e_k U) = eps·sig(e_1 S) + sig(e_{floor(k/2)}(-U'' ∪ W_eps)).  [T] check on 300 random bulks at M = 16 (|U| = 5, 7) and
    M = 32 (|U| = 13), every embedding.
(2) [T] Height decay, level 16 (|U| = 5, exhaustive).  Classes by the norm D of the denominator of w (= norm of sig^+):
    D = 1 (real): 1 824;  17: 8 classes of 176;  81: 2 of 96;  49: 4 of 32;  97: 8 of 32;  113: 8 of 32;  289: 4 of 16;  529: 4 of 16;
    673: 8 of 16;  degenerate (u = 0): 48.  Total 4 368.
(3) [T] Duality with the mod-p window.  At the prime zeta -> 3 above 17, the 240 five-sets with e_2 ≡ 0 are exactly the 48 degenerate bulks,
    the 176 of the class sig = p - conj(p), and the 16 of the class sig = p + p' - conj(p + p'), and no bulk of the real class.
(4) [T] Level 16: the odd part of the divisor of e_2(U) is entirely anti-real.  For every non-degenerate bulk N(e_2(U)) = 2^d·D(U)
    with d in {2, 3, 4}; the real class is exactly the 1 824 bulks of 2-power norm (960 + 512 + 352 at d = 2, 3, 4).  This is not a
    smallness effect: the median norm over all bulks is 68.
(3b) [T] Level 32 real class, exact, from the zero set of e_7 on 14-subsets of mu_32 (§220 data): removing one point from each of the
    723 280 zeros gives 6 837 248 bulks once (the real class: a non-degenerate bulk has one completion) and 173 088 bulks 19 times
    (u = e_6 = e_7 = 0, every completion is a zero).  So C(32, 13)/|real class| = 50.8 < 97, the smallest signature-carrying norm in
    Q(zeta_32): under Conjecture B for the bulk window every non-real class is at most about twice the real class.
(5) [M]+[T] Level 32 (|U| = 13, 20 000 sampled, seed 1).  The 20 largest non-real classes in the sample all have a single-prime
    signature of the smallest norms, D in {97, 193, 289, 353} (12, 3, 4 and 1 classes; 206 sampled members).  For every member
    N(e_6(U))/D factors over {2, 31, 257} with 31 and 257 to even powers (a conjugation-invariant cofactor).  These norms are typical:
    log2 N(e_6(U)) is at most 34.6 on them, against a sample median of 31.8.

The prize is not proved.
"""
import itertools
import random
from collections import Counter, defaultdict

import numpy as np
import sympy as sp

X, T = sp.symbols('x t')


def coeffs(U, n, m):
    ks = np.arange(1, n, 2)
    z = np.exp(2j * np.pi / n)
    E = np.zeros((m + 1, len(ks)), complex)
    E[0] = 1
    for a in U:
        x = z ** (ks * a)
        for i in range(m, 0, -1):
            E[i] = E[i] + E[i - 1] * x
    return E


def phase_key(U, n, k):
    E = coeffs(U, n, k + 1)
    if np.abs(E[k]).min() < 1e-9:
        return 'degenerate', E
    w = -E[k + 1] / E[k]
    if np.allclose(w ** (2 * n), 1, atol=1e-6):
        return 'real', E
    return tuple(np.round(w ** (2 * n), 7)), E


def esym_exact(U, j, n):
    phi = X ** (n // 2) + 1
    c = [sp.Integer(1)] + [sp.Integer(0)] * j
    for a in U:
        for i in range(j, 0, -1):
            c[i] = sp.rem(sp.expand(c[i] + c[i - 1] * X ** a), phi, X)
    return c[j]


def den_norm(U, n, k):
    """Norm of the denominator ideal of w = -e_{k+1}/e_k (= norm of sig^+), from the content of its characteristic polynomial."""
    phi = X ** (n // 2) + 1
    R = sp.Poly(sp.resultant(esym_exact(U, k, n) * T + esym_exact(U, k + 1, n), phi, X), T)
    return abs(R.LC() / sp.gcd_list(R.all_coeffs()))


def norm_exact(U, j, n):
    return abs(sp.resultant(esym_exact(U, j, n), X ** (n // 2) + 1, X))


def level16():
    n, q, k = 16, 5, 2
    cls, size = {}, Counter()
    for U in itertools.combinations(range(n), q):
        key, _ = phase_key(U, n, k)
        cls[U] = key
        size[key] += 1
    table = Counter()
    rep = {}
    for key, s in size.items():
        if isinstance(key, str):
            continue
        U = next(V for V in cls if cls[V] == key)
        D = den_norm(U, n, k)
        table[(int(D), s)] += 1
        rep[key] = int(D)
    assert size['real'] == 1824 and size['degenerate'] == 48, size
    assert dict(table) == {(17, 176): 8, (81, 96): 2, (49, 32): 4, (97, 32): 8, (113, 32): 8, (289, 16): 4, (529, 16): 4,
                           (673, 16): 8}, table
    assert sum(size.values()) == 4368
    print('(2) level 16: real 1824, degenerate 48; (D, class size): #classes =', dict(sorted(table.items())))
    # (3) duality at the prime zeta -> 3 above 17
    p, om = 17, 3

    def e_mod(U, j):
        c = [1] + [0] * j
        for a in U:
            v = pow(om, a, p)
            for i in range(j, 0, -1):
                c[i] = (c[i] + c[i - 1] * v) % p
        return c[j]
    Z = [U for U in cls if e_mod(U, k) == 0]
    part = Counter('degenerate' if cls[U] == 'degenerate' else 'real' if cls[U] == 'real' else (rep[cls[U]], size[cls[U]])
                   for U in Z)
    assert len(Z) == 240 and dict(part) == {'degenerate': 48, (17, 176): 176, (289, 16): 16}, part
    print('(3) mod-17 zeros of e_2 at zeta -> 3: 240 = 48 degenerate + 176 (sig = p - conj p) + 16 (sig = p + p\' - conj) + 0 real')
    # (4) N(e_2(U)) = 2^d·D(U) for every non-degenerate bulk (numerical norm, exact integers)
    ks = np.arange(1, n, 2)
    z = np.exp(2j * np.pi / n)
    dreal, ok, allN = Counter(), True, []
    for U, key in cls.items():
        if key == 'degenerate':
            continue
        E = coeffs(U, n, k)
        N = int(round(float(np.prod(np.abs(E[k])))))
        allN.append(N)
        D = 1 if key == 'real' else rep[key]
        r = N // D
        ok &= N % D == 0 and r & (r - 1) == 0 and r in (4, 8, 16)
        if key == 'real':
            dreal[r] += 1
    assert ok and dict(dreal) == {4: 960, 8: 512, 16: 352} and np.median(allN) == 68, (ok, dreal)
    print('(4) level 16: N(e_2(U)) = 2^d·D(U), d in {2,3,4}, for every non-degenerate bulk; real class = 2-power norms', dict(dreal))


def level32(samples=20000, seed=1, top=20):
    n, q, k = 32, 13, 6
    rng = random.Random(seed)
    fib = defaultdict(list)
    lognorms = []
    for _ in range(samples):
        U = tuple(sorted(rng.sample(range(n), q)))
        key, E = phase_key(U, n, k)
        if key == 'degenerate':
            continue
        lognorms.append(np.sum(np.log2(np.abs(E[k]))))
        if key != 'real':
            fib[key].append(U)
    med = float(np.median(lognorms))
    best = sorted(fib.values(), key=len, reverse=True)[:top]
    Ds = Counter()
    maxlog, members = 0, 0
    for L in best:
        D = int(den_norm(L[0], n, k))
        Ds[D] += 1
        for U in L:
            N = int(norm_exact(U, k, n))
            assert N % D == 0, (U, N, D)
            r = sp.factorint(N // D)
            assert set(r) <= {2, 31, 257} and r.get(31, 0) % 2 == 0 and r.get(257, 0) % 2 == 0, (U, r)
            maxlog = max(maxlog, float(np.log2(N)))
            members += 1
    assert dict(Ds) == {97: 12, 193: 3, 289: 4, 353: 1}, Ds
    assert members == 206 and 31 < med < 32.5 and 34 < maxlog < 35, (members, med, maxlog)
    print('(5) level 32, %d sampled: top %d non-real classes have D =' % (samples, top), dict(Ds),
          '; %d members, cofactor N(e_6)/D on {2, 31, 257} (31, 257 even), max log2 N = %.1f, sample median %.1f'
          % (members, maxlog, med))


def selfconj():
    for M in (16, 32, 64):
        for l in sp.primerange(3, 3000):
            orb, x = set(), 1
            while True:
                x = x * l % M
                if x in orb:
                    break
                orb.add(x)
            assert ((M - 1) in orb) == (l % M == M - 1), (M, l)
    print('(1) -1 in <l> mod M iff l = -1 mod M, for M = 16, 32, 64 and odd primes < 3000')


def fold_law(trials=100, seed=2):
    rng = random.Random(seed)
    for n, q in ((16, 5), (16, 7), (32, 13)):
        k = (q - 1) // 2
        ks = np.arange(1, n, 2)
        z = np.exp(2j * np.pi / n)
        for _ in range(trials):
            U = sorted(rng.sample(range(n), q))
            Us = set(U)
            S = [a for a in U if (a + n // 2) % n not in Us]
            Upp = sorted({(2 * a) % n for a in U if (a + n // 2) % n in Us})   # squares of the pairs, as exponents of zeta_M
            lhs = coeffs(U, n, k)[k]
            # F_S(y) coefficients at every embedding, then the parity part H_eps
            FS = coeffs(S, n, len(S))
            eps = k % 2
            H = FS[eps::2]
            # F_{U''}(-z): coefficients (-1)^l e_l(U''), U'' given by exponents of zeta_M (they are squares)
            FU = coeffs(Upp, n, len(Upp)) * ((-1.0) ** np.arange(len(Upp) + 1))[:, None]
            kk = k // 2
            rhs = sum(FU[l] * H[kk - l] for l in range(len(Upp) + 1) if 0 <= kk - l < len(H))
            assert np.allclose(lhs, rhs, atol=1e-8), (n, U)
    print('(1b) fold law e_k(U) = [z^floor(k/2)] F_{U\'\'}(-z) H_eps(z) checked on %d bulks at every embedding' % (3 * trials))


def real32(path='notes/o026_scripts/middle32_20261021/zeros_e7_n32_t14.npz'):
    from math import comb
    m = np.load(path)['masks'].astype(np.uint64)
    assert len(m) == 723280
    parts = [m[((m >> np.uint64(b)) & np.uint64(1)) == 1] ^ (np.uint64(1) << np.uint64(b)) for b in range(32)]
    _, c = np.unique(np.concatenate(parts), return_counts=True)
    cc = Counter(c.tolist())
    assert dict(cc) == {1: 6837248, 19: 173088}, cc
    ratio = comb(32, 13) / cc[1]
    smallest = min(l if l % 32 == 1 else l ** 2 if pow(l, 2, 32) == 1 else l ** 4 if pow(l, 4, 32) == 1 else l ** 8
                   for l in sp.primerange(3, 400) if l % 32 != 31)
    assert abs(ratio - 50.8) < 0.05 and smallest == 97, (ratio, smallest)
    print('(3b) level 32: real class 6 837 248, degenerate 173 088; C(32,13)/real = %.1f < 97 = smallest signature norm' % ratio)


def main():
    selfconj()
    real32()
    fold_law()
    level16()
    level32()
    print('All claims verified. The prize is not proved.')


if __name__ == '__main__':
    main()

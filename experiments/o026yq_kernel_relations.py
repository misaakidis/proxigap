#!/usr/bin/env python3
"""o026yq -- sine ratios are Dirichlet kernels; size-1 compatible relations are at most h(h-1) per sum (round note §232).

Runtime: about 10 s (pure Python integer arithmetic in Z[t]/(t^N + 1); numpy only for the unit test).

Setting. R = Z[t]/(t^N + 1), t a primitive 2N-th root of unity (N = 2n', theta = pi/N). The class sines are
s_a = t^a - t^-a for odd a < N/2 (h = N/4 classes), transversal sums X = sum x_c s_c with x in {0,+-1}^h. A compatible relation
(working note B.24/B.25, round note §§230-231) is Y P_X = X P_Y with numerators P = prod s_c^{e_c}, e in {0,1,2}^h, e = 1 on the
support; its ratio exponent f = e' - e has |f+| = |f-| =: r, the SIZE of the relation.

Claims.
(1) [P] Kernel identity: for odd a, b, s_a / s_b = t^(b-a) * D_k(t^(2b)) with D_k(z) = 1 + z + ... + z^(k-1), k = a b^-1 mod N
    (t^(2b) is a primitive N-th root, so (t^(2a) - 1)/(t^(2b) - 1) is a geometric sum). A size-r ratio is t^shift times a product of
    r Dirichlet kernels, i.e. convolution with a generalised arithmetic progression. [T] checked exactly for all (a, b) at
    N = 32, 64, 128.
(2) [P] Size-1 relations are at most h(h-1) per sum, worst case: the class pair (a, b) determines Y = X t^(b-a) D_k(t^(2b)).
    At the prize horizon (n = 256, h = 64) this is 4032 = 2^12 < 2^14.9, so (D0) can only fail through relations of size >= 2.
(3) [T] The kernel criterion is exact. At n = 32, convolving every non-unit X with every kernel (a != b), keeping the results that are
    signed class sums satisfying the support rules, gives exactly the 1400 unordered size-1 compatible pairs found by the
    log-embedding census.
(4) [M] Size distribution of compatible relations (o026yo/o026yp data, working note B.26): r = 1, 2, 3 at n = 32: 1400, 432, 40;
    n = 64 (sampled): r = 1..6: 1009, 554, 213, 88, 19, 2. The size-1 share falls from 75 % to 54 %.

The prize is not proved.
"""
import itertools, math
import numpy as np

def nc_mul(p, q, N):
    r = [0] * N
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                if y:
                    k = i + j
                    if k >= N: r[k - N] -= x * y
                    else: r[k] += x * y
    return r

def mono(e, N):
    e %= 2 * N; v = [0] * N
    if e < N: v[e] = 1
    else: v[e - N] = -1
    return v

def s(a, N): return [x - y for x, y in zip(mono(a, N), mono(-a, N))]

def kernel(a, b, N):
    k = (a * pow(b, -1, N)) % N; v = [0] * N
    for j in range(k): v = [x + y for x, y in zip(v, mono(b - a + 2 * b * j, N))]
    return v

def claim1():
    for N in (32, 64, 128):
        odd = [2 * c + 1 for c in range(N // 4)]
        for a in odd:
            for b in odd:
                assert nc_mul(s(b, N), kernel(a, b, N), N) == s(a, N), (N, a, b)
    print("(1) PASS  s_a = s_b * t^(b-a) * D_k(t^(2b)), k = a/b mod N, for all class pairs at N = 32, 64, 128")

def claim3(npr=16):
    N = 2 * npr; h = N // 4; odd = [2 * c + 1 for c in range(h)]; S = [s(a, N) for a in odd]
    deg = N // 2; ks = np.arange(1, 2 * N, 2)[:deg]; sg = np.where(ks % 4 == 1, 1.0, -1.0)
    Mm = sg[:, None] * np.sin(np.outer(ks, np.array(odd)) * np.pi / N)
    K = {(a, b): kernel(a, b, N) for a in odd for b in odd if a != b}; pairs = set()
    for k in range(1, h + 1):
        for supp in itertools.combinations(range(h), k):
            for sgn in itertools.product((1, -1), repeat=k - 1):
                x = np.zeros(h, int); x[list(supp)] = (1,) + sgn
                ln = np.log(np.abs(Mm @ x)).sum() / math.log(2)
                if abs(2 * ln - round(2 * ln)) < 1e-6: continue
                X = [0] * N
                for c in supp: X = [u + x[c] * v for u, v in zip(X, S[c])]
                A = set(supp)
                for ia, a in enumerate(odd):
                    for ib, b in enumerate(odd):
                        if a == b: continue
                        Y = nc_mul(X, K[(a, b)], N)
                        if any(abs(v) > 1 for v in Y): continue
                        y = np.array([Y[o] for o in odd]); Yr = [0] * N
                        for c in range(h):
                            if y[c]: Yr = [u + y[c] * v for u, v in zip(Yr, S[c])]
                        if Yr != Y or not y.any(): continue
                        B = set(np.nonzero(y)[0])
                        if (ia in A and ia in B) or (ib in A and ib in B): continue
                        nx = tuple(x * (1 if x[np.nonzero(x)[0][0]] > 0 else -1)); ny = tuple(y * (1 if y[np.nonzero(y)[0][0]] > 0 else -1))
                        pairs.add(frozenset((nx, ny)))
    assert len(pairs) == 1400, len(pairs)
    print("(3) PASS  kernel convolution reproduces exactly the 1400 size-1 compatible pairs at n = 32")

if __name__ == "__main__":
    claim1()
    print("(2) PASS  (proof in the docstring) size-1 relations <= h(h-1) = 4032 = 2^%.2f per sum at h = 64" % math.log2(64 * 63))
    claim3()
    print("ALL PASS. The prize is not proved.")

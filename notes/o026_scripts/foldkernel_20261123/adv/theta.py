"""Construction A theta series of C' = RS[F_p, mu_n, n - D] + <u, v>, small p, exhaustive.

L = {x in Z^n : x mod p in C'}.  For norms m < ((p+1)/2)^2 every lattice vector of norm m is the minimal lift (entries in
(-p/2, p/2)) of a codeword, so a(m) = #{c in C' : sum_i r_i^2 = m}, r_i the centered residue.  Compare with the average over
random [n, k+2] codes (Siegel-Weil / Eisenstein part): E a(m) = [m == 0] + #{x in Z^n : |x|^2 = m, x != 0 mod p, |x_i| < p/2}
* p^{(k+2) - n}.  The deviation a(m) - E a(m) is the cusp part.  Lines: clean (C' MDS), bad (C' has low Hamming weight words),
and the RS code alone for reference.
usage: python3 theta.py p n D lines seed
"""
import sys, itertools
import numpy as np
p, n, D, LINES, SEED = map(int, sys.argv[1:6])
k = n - D
rng = np.random.default_rng(SEED)
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
w = pow(g, (p - 1) // n, p); dom = [pow(w, i, p) for i in range(n)]
G = np.array([[pow(x, i, p) for x in dom] for i in range(k)], dtype=np.int64)
MMAX = ((p + 1) // 2) ** 2
cent = np.array([min(r, p - r) for r in range(p)], dtype=np.int64)
sq = cent ** 2


def theta_and_hamming(Gm):
    kk = Gm.shape[0]
    a = np.zeros(MMAX, dtype=np.int64); ham = np.zeros(n + 1, dtype=np.int64)
    msgs_iter = itertools.product(range(p), repeat=kk - 2)
    tail = np.array(list(itertools.product(range(p), repeat=2)), dtype=np.int64)    # p^2 x 2
    for head in msgs_iter:
        head = np.array(head, dtype=np.int64)
        base = head @ Gm[:kk - 2] % p                                                    # n
        words = (base[None, :] + tail @ Gm[kk - 2:]) % p                                 # p^2 x n
        nrm = sq[words].sum(1)
        a += np.bincount(nrm[nrm < MMAX], minlength=MMAX)[:MMAX]
        ham += np.bincount((words != 0).sum(1), minlength=n + 1)
    return a, ham


# Eisenstein (average) prediction: vectors of Z^n with |x_i| <= (p-1)/2, not 0 mod p, by norm
vals = np.arange(-(p - 1) // 2, (p - 1) // 2 + 1)
cnt1 = np.bincount(vals ** 2, minlength=MMAX)[:MMAX]            # one coordinate
dist = np.zeros(MMAX); dist[0] = 1
for _ in range(n):
    dist = np.convolve(dist, cnt1)[:MMAX]
eis = dist.copy(); eis[0] = 0
eis = eis * float(p) ** ((k + 2) - n); eis[0] = 1


def syn_profile(u, v):
    return None


print(f"p={p} n={n} D={D} k={k}: C' = [n, k+2]; theta coefficients a(m) for m < {MMAX}", flush=True)
for t in range(LINES):
    u = rng.integers(0, p, n); v = rng.integers(0, p, n)
    Gm = np.vstack([G, u, v])
    a, ham = theta_and_hamming(Gm)
    low = {wt: int(ham[wt]) // (p - 1) for wt in range(1, D)}
    show = [m for m in range(1, 41) if a[m] or eis[m] >= 0.5]
    dev = {m: int(a[m]) - round(eis[m], 1) for m in show[:14]}
    l2 = float(np.sqrt(np.sum((a[1:MMAX] - eis[1:MMAX]) ** 2) / np.sum(eis[1:MMAX] ** 2)))
    print(f"  line {t}: Hamming low-weight words / (p-1) {low} | a(m) - Eisenstein for small m {dev} | "
          f"relative L2 cusp size over m < {MMAX}: {l2:.4f}", flush=True)

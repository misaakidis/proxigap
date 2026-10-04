# The universal certificate Phi_{n1} (n1 = 7) as a Laurent polynomial in sigma_1..sigma_7, computed with dense multivariate arrays
# (exponents in [-4,4] per variable: 9^7 entries) and FFT convolution, rounded to integers and verified against the univariate build(ks).
# Then the chamber function  T(rho) = sum_gamma f_gamma (-1)^floor(gamma.rho),  rho in (-1,1]^7, with Tr_{L/Q}(Z) = (n/32) T(k/n):
# sample random rho and report whether T ever vanishes.  Saves Phi_7 support to universal7.npz.
import sys, os, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build

n1 = 7; m = (n1 - 1) // 2
B = 2                                      # ladders have exponents in [-2, 2] per variable
S = 2 * B + 1                              # 5
shape = (S,) * n1
def mono(idx):                             # unit monomial array with exponents idx (tuple in [-B,B])
    A = np.zeros(shape, dtype=np.int64); A[tuple(i + B for i in idx)] = 1; return A
# elementary symmetric polynomials of y_i = sigma_i + sigma_i^-1, via exact integer arrays: multiplication by y_i is a shift along axis i
def mul_y(A, i):                           # A * (sigma_i + sigma_i^-1), exponents stay within [-B, B] (degree <= 2 per variable guaranteed)
    out = np.zeros_like(A)
    out[(slice(None),) * i + (slice(1, None),)] += A[(slice(None),) * i + (slice(0, -1),)]     # * sigma_i  (shift +1)
    out[(slice(None),) * i + (slice(0, -1),)] += A[(slice(None),) * i + (slice(1, None),)]     # * sigma_i^-1 (shift -1)
    return out
t0 = time.time()
e = [np.zeros(shape, dtype=np.int64) for _ in range(n1 + 1)]
e[0][(B,) * n1] = 1
for i in range(n1):
    for k in range(i + 1, 0, -1):
        e[k] = e[k] + mul_y(e[k - 1], i)
a = sum(2 ** (m - j) * e[2 * j] for j in range(m + 1))
b = sum(-(2 ** (m - j)) * e[2 * j + 1] for j in range(m + 1))
def mul_e(A, k):                           # multiply by e_k(y): expand e_k as sum over subsets -> use repeated mul_y via inclusion: simpler: direct convolution in small box
    # A has exponents in [-B,B]; e_k has exponents in [-1,1]; product in [-B-1, B+1] but degree<=2 per variable is guaranteed for our uses; do exact loop over e_k support
    out = np.zeros_like(A)
    idx = np.argwhere(e[k] != 0)
    for ix in idx:
        c = e[k][tuple(ix)]
        sh = [int(v) - B for v in ix]
        src = tuple(slice(max(0, -s), S - max(0, s)) for s in sh)
        dst = tuple(slice(max(0, s), S - max(0, -s)) for s in sh)
        out[dst] += c * A[src]
    return out
Q1 = mul_e(a, 1) + b
Q2 = mul_e(a, 3) + mul_e(b, 2)
print(f"|Q1| = {np.count_nonzero(Q1)}, |Q2| = {np.count_nonzero(Q2)} monomials; max |coeff| {abs(Q1).max()}, {abs(Q2).max()} ({time.time()-t0:.1f}s)", flush=True)
# quarter turn: coefficient of sigma^gamma times i^{sum gamma}
grid = np.indices(shape).sum(axis=0) - n1 * B        # sum of exponents
tw = 1j ** (grid % 4)
tQ1 = Q1 * tw; tQ2 = Q2 * tw
# products via FFT in a 9^7 box
S2 = 4 * B + 1
shape2 = (S2,) * n1
def conv(A, Bm):
    FA = np.fft.fftn(A, s=shape2); FB = np.fft.fftn(Bm, s=shape2)
    return np.fft.ifftn(FA * FB)
t0 = time.time()
G = conv(Q2, tQ1) + conv(tQ2, Q1) + 2 * (n1 - 1) * conv(Q1, tQ1)
Gpp = G / 2
f = -1j * Gpp                                        # should be real integer
err = abs(f.imag).max(); fr = np.rint(f.real); err2 = abs(f.real - fr).max()
f = fr.astype(np.int64)
print(f"universal f = -i G'': max imaginary residue {err:.2e}, max rounding residue {err2:.2e}; support {np.count_nonzero(f)} monomials, max |coeff| {abs(f).max()}, l1 {abs(f).sum()} ({time.time()-t0:.1f}s)", flush=True)
# exponent vectors: index -> gamma in [-4,4] (the convolution box is [0, 8] -> gamma = idx - 2B... careful: exponents of product range [-2B, 2B] mapped to [0, 4B])
idx = np.argwhere(f != 0)
gam = idx - 2 * B
coef = f[tuple(idx.T)]
print("sum of exponents mod 4 (should be 2 for all):", set((gam.sum(axis=1) % 4).tolist()))
print("iota-odd check f(-gamma) = -f(gamma):", all(f[tuple((-g + 2 * B))] == -c for g, c in zip(gam[:200], coef[:200])))
np.savez("universal7.npz", gam=gam, coef=coef)
# verify against the univariate build for one configuration at n = 64
ks = [1, 17, 33, -15, 9, 5, 37]
Q1u, Q2u, Gu = build(ks)
fu = {}
for e_, (A_, B_) in Gu.items():
    assert A_ % 2 == 0 and B_ % 2 == 0 and A_ // 2 == 0
    if B_ // 2: fu[e_] = B_ // 2
fv = {}
for g, c in zip(gam, coef):
    e_ = int(np.dot(g, ks)); fv[e_] = fv.get(e_, 0) + int(c)
fv = {k: v for k, v in fv.items() if v}
print("univariate agreement with build(ks):", fv == fu, " (|fu| =", len(fu), ")")
# chamber function
def T(rho):                                           # rho array (..., n1)
    x = rho @ gam.T                                   # (..., |supp|)
    return (coef * (1 - 2 * (np.floor(x).astype(np.int64) & 1))).sum(axis=-1)
rng = np.random.default_rng(1)
tot = 0; zeros = 0; vals = []
t0 = time.time()
for batch in range(160):
    rho = rng.uniform(-1, 1, size=(25, n1))
    v = T(rho); tot += len(v); zeros += int((v == 0).sum()); vals.append(v)
vals = np.concatenate(vals)
print(f"chamber function T(rho) on {tot} random real points: zeros {zeros}; |T| min {abs(vals).min()} max {abs(vals).max()}; all even: {bool((vals % 2 == 0).all())}; ({time.time()-t0:.1f}s)")
# check: T(k/n) for the centred configuration should be 2 * band = 2 * 97184
print("T(k/n) centred =", int(T(np.array(ks) / 64.0)), " (expect 2*97184 =", 2 * 97184, ")")

# Exact support of the universal certificate Phi_{n1} in the sigma-variables (box [-4,4]^{n1}), via the (y,w)-array and per-variable conversion.
import numpy as np, itertools, sys, time
n1 = int(sys.argv[1]); m = (n1 - 1) // 2
t0 = time.time()
sh = (3,) * n1
def esyms():
    # e_k(y) as (3,)*n1 arrays, multilinear
    e = [np.zeros(sh, dtype=np.int64) for _ in range(n1 + 1)]
    for k in range(n1 + 1):
        for S in itertools.combinations(range(n1), k):
            idx = tuple(1 if i in S else 0 for i in range(n1)); e[k][idx] = 1
    return e
e = esyms()
def shift(A, i):   # multiply by y_i
    B = np.zeros_like(A); B[(slice(None),) * i + (slice(1, None),)] = A[(slice(None),) * i + (slice(0, 2),)]; return B
def mul(A, B):     # product of two multilinear polys (degree <= 1 each) -> degree <= 2: FFT conv on size 3 per axis is exact for small ints
    FA = np.fft.fftn(A, s=sh); FB = np.fft.fftn(B, s=sh)
    return np.rint(np.fft.ifftn(FA * FB).real).astype(np.int64)
a = sum((2 ** (m - j)) * e[2 * j] for j in range(m + 1)); b = -sum((2 ** (m - j)) * e[2 * j + 1] for j in range(m + 1))
Q1 = sum(shift(a, i) for i in range(n1)) + b
Q2 = mul(e[3], a) + mul(e[2], b)
print("Q1 nonzero", np.count_nonzero(Q1), "Q2 nonzero", np.count_nonzero(Q2), f"[{time.time()-t0:.1f}s]")
# G(y, w) = Q2(y) Q1(w) + Q1(y) Q2(w) + 2(n1-1) Q1(y) Q1(w): shape (3,)*n1 x (3,)*n1 -> reorder to per-variable (y_i, w_i) pairs
G = np.multiply.outer(Q2, Q1) + np.multiply.outer(Q1, Q2) + 2 * (n1 - 1) * np.multiply.outer(Q1, Q1)
perm = []
for i in range(n1): perm += [i, n1 + i]
G = np.transpose(G, perm).reshape((9,) * n1)          # index 3*a_i + b_i per variable
# conversion matrix: (a,b) -> Laurent poly in sigma, exponents -4..4 : (s+1/s)^a (i(s-1/s))^b
M = np.zeros((9, 9), dtype=complex)
from numpy.polynomial import polynomial as Pl
for a_ in range(3):
    for b_ in range(3):
        # poly in s with offset: represent as coefficients of s^{-4..4}
        p = np.zeros(9, dtype=complex); p[4] = 1
        for _ in range(a_): p = np.roll(p, 1) + np.roll(p, -1)          # multiply by (s + 1/s)
        for _ in range(b_): p = 1j * (np.roll(p, 1) - np.roll(p, -1))   # multiply by i(s - 1/s)
        M[3 * a_ + b_] = p
Gc = G.astype(complex)
for ax in range(n1):
    Gc = np.moveaxis(np.tensordot(Gc, M, axes=([ax], [0])), -1, ax)
Gc = np.rint(Gc.real) + 1j * np.rint(Gc.imag)
supp = np.argwhere(Gc != 0); A = supp - 4
print(f"n1={n1}: support size {len(A)}; all Sum alpha = 2 mod 4: {all((A.sum(1) % 4) == 2)}; max|alpha_i| = {np.abs(A).max()}; purely imaginary coefficients: {np.all(Gc.real == 0)}  [{time.time()-t0:.1f}s]")
np.save(f"phi{n1}_coeffs.npy", Gc)
# faces: top degree, {alpha_1 = 4}, {alpha_1 = 4, alpha_2 = -4}
deg = A.sum(1); print(" total degree range", deg.min(), deg.max(), " #monomials at max degree", (deg == deg.max()).sum())
F1 = Gc[8]                      # alpha_1 = 4
F12 = Gc[8, 0]                  # alpha_1 = 4, alpha_2 = -4
print(" face a1=4: nonzero", np.count_nonzero(F1), "; face a1=4,a2=-4: nonzero", np.count_nonzero(F12))
# test the merge property of the face polynomials numerically: evaluate at random points with sigma_3 = -sigma_2 (for F1) etc.
rng = np.random.default_rng(1)
def ev(C, sig):   # C: array over exponents -4..4 in len(sig) variables
    val = 0
    for idx in zip(*np.nonzero(C)):
        val += C[idx] * np.prod([s ** (k - 4) for s, k in zip(sig, idx)])
    return val
def rnd(k): return np.exp(2j * np.pi * rng.random(k)) * np.exp(rng.normal(0, 0.3, k))
sig = rnd(n1 - 1); sig2 = sig.copy(); sig2[1] = -sig2[0]
print(" F1 at random:", abs(ev(F1, sig)), " F1 with sigma_3 = -sigma_2:", abs(ev(F1, sig2)))
sig = rnd(n1 - 2); sig2 = sig.copy(); sig2[1] = -sig2[0]
print(" F12 at random:", abs(ev(F12, sig)), " F12 with an antipodal pair among the rest:", abs(ev(F12, sig2)))
if n1 == 7:
    sig3 = sig.copy(); sig3[1] = -sig3[0]; sig3[3] = -sig3[2]
    print(" F12 with two antipodal pairs among the rest:", abs(ev(F12, sig3)))

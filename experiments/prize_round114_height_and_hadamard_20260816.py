#!/usr/bin/env python3
"""ROUND 114 -- the Amoroso-Dvornicich kissing bound, the Hadamard rigidity of
balanced lattices, the Mahler/resultant certificate, and the root discriminant.
"""
import sys, itertools
import numpy as np
from math import log2, log, exp, pi, sqrt
sys.path.insert(0, "experiments")
from prize_round111_banaszczyk_20260816 import q_and_A
from prize_round111_selfreciprocal_20260816 import setup, is_prime

h, s = 128, 130
q, W = q_and_A(h, s); sig = sqrt(pi/log(1/q))
AD = log(5)/12

def bound_h_of_u(logp, j=16.0):
    """h(u) upper bound for two generators of the same ideal at ||r||^2 = j."""
    GM = 2.0**(logp/64)
    if j <= GM: return None, GM
    S = 128*log(j/GM)
    log2_bmin = 2*logp - 127*log2(128*j/127)
    bmin = 2.0**log2_bmin
    if bmin <= 0 or bmin >= j: return None, GM
    A = log(j/bmin); g = 2*(exp(-A)-1+A)/A**2
    SL2 = 2*S/g
    return sqrt(128*SL2)/256, GM

print("="*90); print("114-C.  THE HEIGHT BOUND AND ITS EXACT DOMAIN IN p"); print("="*90)
print(f"  Amoroso-Dvornicich: h(u) >= log5/12 = {AD:.6f} for u in Q^ab not a root of unity")
print(f"{'log2 p':>9} {'p^(1/64)':>10} {'h(u) bound':>11} {'<= AD?':>8} {'N(a) <= ':>9} {'#minvecs <=':>12}")
for lp in (254.0, 254.4, 254.55, 254.6, 255.0, 255.5, 255.9):
    hb, GM = bound_h_of_u(lp)
    Na = 2.0**(64*log2(16.0) - lp)
    nid = int(np.floor(log2(max(Na,1)))) + 1     # ideals of norm <= Na: powers of the ramified q_2
    print(f"{lp:9.2f} {GM:10.5f} {hb:11.6f} {str(hb<=AD):>8} {Na:9.3f} {256*nid:12d}")
print("  (2 is totally ramified in Q(zeta_256): the only ideals of norm <= 2^m are q_2^i.)")
print(f"  => the argument holds for log2 p >= ~254.55; the prize's |F| ~ 2^255 is inside.")

print(); print("="*90); print("114-D.  HADAMARD RIGIDITY OF A BALANCED LATTICE"); print("="*90)
logp = 255.0
print("  balance (lambda_1 = lambda_h = 4) gives 128 independent vectors of norm^2 16,")
print("  spanning L' with det(L') = [L:L'] p >= p, and Hadamard det(Gram) <= 16^128:")
print(f"    [L:L'] <= 16^64/p = 2^{{{64*log2(16)-logp:.2f}}} = {2**(64*4-logp):.1f}")
print(f"    det(Gram/16) >= p^2/16^128 = 2^{{{2*logp-512:.2f}}} = {2**(2*logp-512):.4f}")
mu_min_bound = 0.25/ (128/127)**127
A = log(1/mu_min_bound); g = 2*(exp(-A)-1+A)/A**2
SL2 = 2*log(4.0)/g
print(f"    eigenvalues mu_i of Gram/16: sum = 128, prod >= 1/4, so mu_min >= {mu_min_bound:.4f}")
print(f"    => sum_i (log mu_i)^2 <= {SL2:.4f}, i.e. the Gram matrix of the minimal-vector")
print(f"       basis is within log-Frobenius distance {sqrt(SL2):.3f} of 16*I in dimension 128.")

print(); print("="*90); print("114-E.  THE MAHLER / RESULTANT CERTIFICATE"); print("="*90)
print("  N(beta) = Res(R, x^h + 1) = a_d^h prod_j (rho_j^h + 1), so |N| <= 2^deg M(R)^h,")
print(f"  hence  M(R) >= (p/2^{{h-1}})^(1/h) = 2^{{{(logp-127)/128:.4f}}} = {2**((logp-127)/128):.4f}")
print("  (weaker than AM-GM via Landau's M(R) <= ||R||_2, but a different invariant:")
print("   it constrains the ROOTS of R, not its coefficients.)")
# numeric check of the resultant identity at n=16
n2, h2 = 16, 8
zc = np.exp(2j*np.pi*np.arange(1, n2, 2)/n2)
rng = np.random.default_rng(9); bad = 0; tested = 0; worst = 0.0
for _ in range(3000):
    r = rng.integers(-2, 3, size=h2)
    if not r.any(): continue
    tested += 1
    v = sum(r[i]*zc**i for i in range(h2))
    N = float(np.real(np.prod(v)))
    rts = np.roots(r[::-1][np.argmax(r[::-1] != 0):]) if np.any(r) else []
    d = h2 - 1 - int(np.argmax(r[::-1] != 0))
    ad = r[d] if d >= 0 else 0
    if ad == 0 or len(rts) == 0:
        continue
    N2 = (ad**h2) * np.real(np.prod(rts**h2 + 1))
    if abs(N - N2) > 1e-6*max(1, abs(N)): bad += 1
    M = abs(ad)*np.prod(np.maximum(1.0, np.abs(rts)))
    worst = max(worst, abs(N)/(2**d * M**h2))
print(f"  resultant identity checked on {tested} vectors: {bad} mismatches")
print(f"  max |N| / (2^deg M(R)^h) over those: {worst:.4f}   (must be <= 1)")

print(); print("="*90); print("114-F.  ROOT DISCRIMINANT: WHY THESE FIELDS GIVE BAD PACKINGS"); print("="*90)
print(f"{'n':>7} {'log2|d_K|':>10} {'root disc':>11}")
for k in range(4, 11):
    n = 2**k; phi = n//2
    ld = phi*(k-1) - 1
    print(f"{n:7d} {ld:10d} {2**(ld/phi):11.3f}")
print("  rd(Q(zeta_{2^k})) = 2^{k-1-2^{1-k}} ~ n/2, GROWING with n.")
print("  Vlad-ut's lattices with exponentially large kissing numbers need BOUNDED root")
print("  discriminant (the best known towers sit at ~82.2); at n=256 we are at 127.1,")
print("  already past it -- so these ideal lattices are, structurally, bad packings.")

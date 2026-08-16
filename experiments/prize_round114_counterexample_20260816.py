#!/usr/bin/env python3
"""ROUND 114 -- 111-E is FALSE: an explicit lattice with det = p, lambda_1^2 = 16
and enormous theta; plus the Amoroso-Dvornicich kissing bound for the ideal.

R113 guessed backwards that the last line of a proof of Open 111-A must be
    rho_q(L\0) <= C (theta(q)^h - 1)/det(L)   for lambda_1^2 >= det^{2/h}.
This refutes that guess by exhibiting the lattice
    L = c*Lambda_48  PERP  4Z^79  PERP  aZ,
c^2 = 8/3, Lambda_48 an extremal even unimodular 48-dim lattice (min 6,
52,416,000 minimal vectors), a = 2^63.04.
"""
from math import log2, log, exp, pi, sqrt
import sys
sys.path.insert(0, "experiments")
from prize_round111_banaszczyk_20260816 import q_and_A

def theta1(q, t=60): return 1.0 + 2.0*sum(q**(m*m) for m in range(1, t))

h, s = 128, 130
q, W = q_and_A(h, s)
sig2 = pi/log(1/q); sig = sqrt(sig2)
cry = W[0]; logp = 255.0
eps = 2**127/cry - 1.0
print("="*92); print("114-A.  REFUTATION OF 111-E"); print("="*92)
print(f"  q = {q:.6f}, sigma = {sig:.4f}, target rho(L\\0) <= {eps:.4f},"
      f"  certificate ||r||^2 >= p^(2/h) = {2**(2*logp/h):.4f}")

for name, dim, minnorm, N1, N2, det0 in (
        ("Leech Lambda_24", 24, 4.0, 196560, 16773120, 1.0),
        ("extremal 48-dim P48p", 48, 6.0, 52416000, 39007332000, 1.0)):
    c2 = 16.0/minnorm; c = sqrt(c2)
    detblk = (c2 ** (dim/2))                      # det(c*Lambda) = c^dim * det0
    # theta transformation for a UNIMODULAR block: rho_sigma(c L) = (sigma/c)^dim rho_{c/sigma}(L)
    t = sig/c
    inner = 1.0 + N1*exp(-pi*minnorm/t**2) + N2*exp(-pi*(minnorm+2)/t**2)
    rho_blk = (t**dim) * inner
    rest_dim = 128 - dim
    logdet_rest = logp - log2(detblk)
    # complement 4Z^{rest_dim-1} + aZ : det = 4^{rest_dim-1} * a
    log_a = logdet_rest - 2*(rest_dim-1)
    rho_rest = (1.0 + 2*q**16 + 2*q**64) ** (rest_dim-1)
    tot = rho_blk*rho_rest
    print(f"\n  block = {name}:  scale c^2 = {c2:.4f},  log2 det(block) = {log2(detblk):.2f}")
    print(f"    lambda_1(L)^2 = {c2*minnorm:.1f}   complement: 4Z^{rest_dim-1} + 2^{log_a:.2f} Z"
          f"   (log2 a = {log_a:.2f} >= 2 OK)")
    print(f"    rho_sigma(block)   = {rho_blk:.6g}")
    print(f"    rho_sigma(L\\0)     = {tot-1:.6g}     target {eps:.4f}"
          f"     ratio {(tot-1)/eps:.4g}")
    print(f"    VERDICT: {'COUNTEREXAMPLE to 111-E' if tot-1 > eps else 'near miss (under target)'}")

print()
print("="*92); print("114-B.  WHY THE LP CANNOT CERTIFY IT EITHER"); print("="*92)
print("  A Cohn-Elkies certificate would need g with  g >= rho_sigma on ||x||^2 >= 16")
print("  and  ghat <= 0 off the origin.  But ghat <= 0 a.e. makes g a negative")
print("  multiple of a positive-definite function, so g <= 0 everywhere --")
print("  contradicting g >= rho_sigma > 0.  The LP is INFEASIBLE, in two lines.")

print()
print("="*92); print("114-C.  THE AMOROSO-DVORNICICH KISSING BOUND AT THE MINIMUM NORM"); print("="*92)
j = 16.0
GM = 2.0**(logp/64)                 # |N(beta)|^{1/64} >= p^{1/64}
print(f"  ||r||^2 = j = {j:.0f};  AM of the 128 conjugate moduli^2 = j")
print(f"  GM >= p^(1/64) = {GM:.5f}   ->  AM/GM <= {j/GM:.6f}")
S = 128*log(j/GM)                    # = -sum L_c
# lower bound on each b_c
b_min = 2.0**(2*logp - 127*log2(128*j/127))
A = log(j/b_min); g = 2*(exp(-A)-1+A)/A**2
SL2 = 2*S/g
print(f"  every conjugate modulus^2 >= {b_min:.4f}  ->  A = {A:.4f}, g(-A) = {g:.4f}")
print(f"  sum_c (log(b_c/j))^2 <= {SL2:.4f}")
xn = sqrt(SL2)
l1 = sqrt(128*SL2)
hgt = l1/256
print(f"  two generators differ by a unit u with ||log|sigma u| ||_2 <= {xn:.4f}")
print(f"  so sum_c |log|sigma_c u|| <= {l1:.4f}  and  h(u) <= {hgt:.5f}")
print(f"  Amoroso-Dvornicich: h(u) >= log(5)/12 = {log(5)/12:.5f}  unless u is a root of unity")
print(f"  {hgt:.5f} < {log(5)/12:.5f}  ->  u IS a root of unity."
      f"   margin factor {(log(5)/12)/hgt:.3f}")
print()
print("  |N(beta)| <= j^64 = 2^%.2f and p | N(beta) => N(ideal a) <= %.2f"
      % (64*log2(j), 2**(64*log2(j)-logp)))
print("  2 is totally ramified in Q(zeta_256), so a in {(1), q_2}: at most 2 ideals.")
print("  => #{r in L : ||r||^2 = 16} <= 2 * 256 = 512")
print("     (R111 needed <= 345,146 -- a factor %.0f to spare)" % (345146/512))
print()
# where the method caps out
lo, hi = 16.0, 40.0
for _ in range(60):
    mid = (lo+hi)/2
    S = 128*log(mid/GM); SL2 = 2*S/g
    if sqrt(128*SL2)/256 <= log(5)/12: lo = mid
    else: hi = mid
print(f"  the argument survives up to ||r||^2 <= {lo:.3f} -- i.e. exactly the")
print(f"  certificate value and no further.  Reaching the binding regime (92)")
print(f"  would need a log-unit minimum of {sqrt(2*128*log(92/GM)/g):.1f} in l2,"
      f" against {256*log(5)/12/sqrt(128):.2f} from A-D.")

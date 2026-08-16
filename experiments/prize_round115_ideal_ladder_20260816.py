#!/usr/bin/env python3
"""ROUND 115 -- the class group enters.

`||r||^2 = j` forces `(beta) = P*a` with `N(a) <= j^{64}/p`.  So `lambda_1(P)^2 <= j`
requires SOME ideal `a` of norm `<= j^{64}/p` to make `P*a` principal.  By Chebotarev
(for the Hilbert class field) the primes equidistribute over the `h_K` ideal classes,
so the density of such `p` is at most `#{a : N(a) <= Y} / h_K`.

The point of this round: in `Z[zeta_256]` the ideals of small norm are extremely
few, because EVERY unramified prime ideal has norm `= 1 (mod 256)`.
"""
import sys
from math import log2
sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup

n, h, logp = 256, 128, 255.0
hminus = 10449592865393414737

print("=" * 92)
print("115. SMALL-NORM IDEALS OF Z[zeta_256], AND THE CLASS-GROUP LADDER")
print("=" * 92)
print(f"  h^-(Q(zeta_256)) = {hminus:,} = 2^{log2(hminus):.3f}")
print("  (computed from the analytic class number formula and checked against")
print("   h^- = 1, 1, 1, 17, 359057 for m = 8, 16, 32, 64, 128).")
print("  h_K = h^+ h^- >= h^-, so every density below is an upper bound.")
print()
print("  FACT.  An unramified prime ideal has norm l^f with f = ord_256(l), so")
print("         N(P) = l^f = 1 (mod 256):  every unramified prime ideal has norm >= 257.")
print("         2 is totally ramified, giving one prime q_2 of norm 2.")
print("  =>  every ideal has norm 2^e * m with m = 1 (mod 256), and")
print("  =>  THE ONLY IDEALS OF NORM < 257 ARE q_2^e, e = 0..7 (norms 1,2,4,...,128).")
sm = next(l for l in range(257, 10**6, 256) if is_prime(l))
print(f"      (the smallest completely split rational prime is {sm} = 2^8+1, a FERMAT prime)")
print()
print("  THE LADDER")
print(f"{'j':>7} {'Y = j^64/p':>13} {'ideals of norm <= Y':>28} {'density of bad p':>18}")
for j in (16, 17, 17.26, 18, 20):
    lY = 64 * log2(j) - logp
    Y = 2.0 ** lY
    if Y < 1:
        note, nid = "none (Y < 1: impossible)", 0
    elif Y < 257:
        e = int(log2(Y)); nid = e + 1
        note = f"exactly {nid}: q_2^0 .. q_2^{e}"
    else:
        nid, note = None, "q_2^e and primes of norm 257+"
    d = (nid / hminus) if nid else None
    print(f"{j:>7} {('2^%.2f' % lY):>13} {note:>28} "
          f"{('2^%.2f' % log2(d) if d else '--'):>18}")
print()
Y17 = 2.0 ** (64 * log2(17) - logp)
print(f"  THEOREM 115-A.  lambda_1(P)^2 <= 17 forces N(a) <= 17^64/p = {Y17:.1f} < 128,")
print("  so a = q_2^e with e <= 6: at most 7 ideals.  Hence")
print(f"     density of p = 1 mod 256 with lambda_1(P)^2 <= 17  is  <= 7/h_K <= 2^{log2(7/hminus):.2f}")
print("     i.e. lambda_1(P)^2 >= 18 for all but a 2^{-60.4} density of primes.")
print()
print("  Where the class group stops helping: #ideals ~ kappa_K Y reaches h_K at")
print(f"     Y ~ 2^{log2(hminus):.1f}, i.e. j ~ (p h_K)^(1/64) = {2 ** ((logp + log2(hminus)) / 64):.1f}")
print("  so this route can in principle reach lambda_1^2 ~ 31, against the certificate's")
print("  16 and the Gaussian heuristic's 124.")
print()
print("=" * 92)
print("  THE LOCAL STRUCTURE AT p: THE SYNDROME VECTOR IS ISOTROPIC")
print("=" * 92)
for (nn, pp) in ((16, 257), (16, 401), (32, 353), (32, 577), (64, 769), (64, 1153)):
    al, _ = setup(nn, pp)
    hh = nn // 2
    v = [pow(al, i, pp) for i in range(hh)]
    print(f"    n={nn:3d} p={pp:5d}:  ||v||^2 = sum_i alpha^(2i) = {sum(x * x for x in v) % pp} mod p")
print("  Reason: alpha^2 has order n/2 = h and the sum runs over a full period.")
print("  So L (x) Z_p = <1>^{h-2} PERP (hyperbolic plane scaled by p): the GENUS of L is")
print("  the same for every p, so the Eisenstein part of the weight-h/2 modular form")
print("  Theta_L is a universal formula, and ALL the p-dependence of rho_sigma(L)")
print("  lives in the CUSPIDAL part.")

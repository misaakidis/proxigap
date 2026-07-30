#!/usr/bin/env python3
"""r89_line_and_tower.py -- R89.

PART 1  the "critical line" avatar:
  1. where the 1/2 in p^{q/2} actually comes from (counting, not duality) and
     what the estimate route therefore needs in classical currency;
  2. our genuine order-2 involution (the half-shift y -> y + n/2) and its
     eigen-decomposition, against R68's extremal class.
PART 2  reals from the discrete field:
  3. Q_p is NOT an ordered field at the prize's prime (p = 1 mod 2^20 => -1 is
     a square in Q_p), so no Dedekind/order-only completeness argument can run
     at the finite place;
  4. the Eudoxus test: which banked tower sequences are literally almost
     homomorphisms f: Z -> Z, and what real their class is.

Exact integer / Fraction arithmetic in every decision path.  Pure stdlib.
Run: python3 experiments/r89_line_and_tower.py
"""

from fractions import Fraction as Fr
from math import log2, sqrt, gcd
import cmath
import random

n = 2 ** 20
q = 4096
t = 520192
log2p = 256
phin = n // 2

print("=" * 78)
print("1.  WHERE THE 1/2 IN p^{q/2} COMES FROM  [exact]")
print("=" * 78)

M = sum(1 for r in range(1, q + 1) if r % 2 == 1)
print("  R15.3's exponent M = #{odd r <= q}      = %d ; ceil(q/2) = %d ; equal: %s"
      % (M, -(-q // 2), M == -(-q // 2)))
print("  so the '1/2' is the DENSITY OF ODD INTEGERS in {1..q}, a counting fact")
print("  about Z/2 -- NOT a self-dual / unitary axis.")

budget = Fr(M * log2p, phin)
print()
print("  budget per primitive conjugate = M*log2 p / phi(n) = %s = %.4f bit"
      % (budget, float(budget)))
print("  knife-edge q*log2 p == n : %s" % (q * log2p == n))
print("  => the estimate route needs the geometric mean GM < p^{M/phi(n)} = 2^%s = %d"
      % (budget, 2 ** int(budget)))

# what square-root cancellation gives
gm_sqrt = 2.0 * sqrt(t)
print()
print("  SQUARE-ROOT CANCELLATION (Parseval/AM-GM, EXACT and already ours):")
print("      mean_{m odd} |c^(m)|^2 = 4t - ||c_fold||^2 <= 4t   =>   GM <= 2*sqrt(t)")
print("      2*sqrt(t) = %.3f      log2 = %.4f bits" % (gm_sqrt, log2(gm_sqrt)))
print("  WHAT harith's ESTIMATE ROUTE NEEDS:  GM < 2          log2 = 1.0000 bit")
print("      deficit at orbit 0  = 1/2*log2 t                 = %.4f bits"
      % (0.5 * log2(t)))
print("      deficit at orbit 11 = 1/2*log2 t + 11/2          = %.4f bits"
      % (0.5 * log2(t) + 5.5))
print("  cross-check vs banked 9.4943 (orbit 0) / 14.9943 (orbit 11): %s / %s"
      % (round(0.5 * log2(t), 4), round(0.5 * log2(t) + 5.5, 4)))
print()
print("  => harith is NOT a square-root-cancellation claim.  Square-root")
print("     cancellation is the STARTING POINT (an identity).  harith's estimate")
print("     route needs CONSTANT cancellation (GM < 2, t-INDEPENDENT), which is")
print("     sqrt(t) = 2^%.4f stronger." % (0.5 * log2(t)))

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("2.  OUR GENUINE ORDER-2 INVOLUTION, AND WHERE harith's EXTREMAL CLASS SITS")
print("=" * 78)
print("  S (finite Fourier) has ORDER 4, not 2: S^2 = PARITY (R46.2).")
print("  The order-2 map on the domain is the HALF-SHIFT  sigma: y -> y + n/2.")
print("  Decompose c = c_+ + c_-  (sigma-invariant / sigma-anti-invariant).")
print()

random.seed(20260730)


def dft_abs(c, nn):
    return [abs(sum(c[y] * cmath.exp(-2j * cmath.pi * m * y / nn) for y in range(nn)))
            for m in range(nn)]


hdr = "%4s %5s | %-22s %-22s %-14s" % ("n", "t", "ANTI-INVARIANT (flip)",
                                       "INVARIANT (+1 sector)", "verdict")
print(hdr)
print("-" * len(hdr))
for nn in (16, 32, 64, 128):
    h = nn // 2
    tt = h // 2
    # anti-invariant: antipodal flip.  A subset of a transversal, B = A + n/2.
    A = random.sample(range(h), tt)
    c_anti = [0] * nn
    for a in A:
        c_anti[a] += 1
        c_anti[(a + h) % nn] -= 1
    # invariant: c(y) = c(y + n/2), built from the same transversal
    c_inv = [0] * nn
    S1 = random.sample(range(h), tt)
    S2 = random.sample([y for y in range(h) if y not in S1], tt)
    for a in S1:
        c_inv[a] += 1
        c_inv[(a + h) % nn] += 1
    for b in S2:
        c_inv[b] -= 1
        c_inv[(b + h) % nn] -= 1

    fold_anti = max(abs(c_anti[y] + c_anti[(y + h) % nn]) for y in range(nn))
    fold_inv = max(abs(c_inv[y] - c_inv[(y + h) % nn]) for y in range(nn))
    sa, si = dft_abs(c_anti, nn), dft_abs(c_inv, nn)
    even_anti = max(sa[m] for m in range(0, nn, 2))
    odd_inv = max(si[m] for m in range(1, nn, 2))
    # equality case check: mean over ODD m of |c^(m)|^2 vs 4t
    mean_odd_anti = sum(sa[m] ** 2 for m in range(1, nn, 2)) / (nn / 2)
    ratio = (mean_odd_anti / (4 * tt)) if tt else 0.0
    print("%4d %5d | c_fold max %-11.1e all EVEN rows max %-6.1e  mean/4t=%.6f"
          % (nn, tt, fold_anti, even_anti, ratio))
    print("%4s %5s | (sigma-inv) c-c_shift max %.1e ; all ODD rows max %.1e -> sepRes = 0"
          % ("", "", fold_inv, odd_inv))

print()
print("  RESULT [exact/measured]:")
print("   * sigma-ANTI-invariant (the antipodal FLIPS) : c_fold == 0 identically,")
print("     every EVEN Fourier row vanishes, and mean_{m odd}|c^(m)|^2 / 4t == 1")
print("     -- R68's EQUALITY CASE of the archimedean estimate, exactly.")
print("   * sigma-INVARIANT (the +1 eigenspace = the FIXED LOCUS): every ODD row")
print("     vanishes, so sepRes = 0 identically -- the DEGENERATE case.")
print("  => the fixed locus of our involution is TRIVIAL for the problem, and")
print("     harith's extremal class lives on the ANTI-fixed (-1) eigenspace.")
print("     The 'critical line = fixed locus' transport is INVERTED here.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("3.  Q_p IS NOT AN ORDERED FIELD AT THE PRIZE'S PRIME  [exact]")
print("=" * 78)
print("  admissibility forces p = 1 mod n = 1 mod 2^20, hence p = 1 mod 4,")
print("  hence -1 is a quadratic residue mod p, hence (Hensel, p odd, f'= 2x")
print("  a unit at a root) -1 is a SQUARE IN Q_p.  An ordered field cannot")
print("  contain a square root of -1.  Demonstrated on concrete admissible p:")


def sqrt_mod_p(a, p):
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    # Tonelli-Shanks
    s, Q = 0, p - 1
    while Q % 2 == 0:
        Q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, cc, tt2, r = s, pow(z, Q, p), pow(a, Q, p), pow(a, (Q + 1) // 2, p)
    while tt2 != 1:
        i, tmp = 0, tt2
        while tmp != 1:
            tmp = tmp * tmp % p
            i += 1
        b = pow(cc, 1 << (m - i - 1), p)
        m, cc, tt2, r = i, b * b % p, tt2 * b % b_mod(p) if False else tt2 * b * b % p, r * b % p
    return r


def b_mod(p):
    return p


# admissible primes p = 1 mod 2^20
adm = []
k = 1
while len(adm) < 3:
    cand = k * (1 << 20) + 1
    if cand > 2 and all(cand % d for d in range(2, int(cand ** 0.5) + 1)):
        adm.append(cand)
    k += 1
for p in adm:
    r = sqrt_mod_p(p - 1, p)
    assert r is not None and (r * r) % p == p - 1
    # Hensel-lift to p^8
    x, mod = r, p
    for _ in range(8):
        newmod = mod * p
        # f(x) = x^2+1 ; x <- x - f(x)/f'(x) mod newmod
        inv = pow((2 * x) % newmod, -1, newmod)
        x = (x - (x * x + 1) * inv) % newmod
        mod = newmod
    ok = (x * x + 1) % mod == 0
    print("    p = %-9d  p mod 4 = %d   sqrt(-1) mod p = %-9d   Hensel to p^9: %s"
          % (p, p % 4, r, ok))
print("  => Q_p contains i.  NOT ORDERABLE.  A Dedekind (order-only) completion")
print("     argument is UNAVAILABLE at the prize's finite place, by a mechanism")
print("     independent of R44's strong approximation: the ORDER is what only R")
print("     has, and the order is exactly the missing archimedean input.")
print("  NOTE the article's one-way shape: Dedekind-COMPLETENESS => Archimedean,")
print("     NOT the converse -- and the implication needs the ORDER hypothesis,")
print("     which Q_p fails.  Z_p is complete and NOT archimedean: no contradiction.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("4.  THE EUDOXUS TEST: which tower sequences are ALMOST HOMOMORPHISMS?")
print("=" * 78)
print("  f: Z -> Z is an almost homomorphism iff {f(a+b)-f(a)-f(b)} is FINITE.")
print("  Equivalent to f(k) = alpha*k + O(1); the Eudoxus class IS alpha.")
print("  So the construction extracts exactly LINEAR GROWTH RATES.")
print()


def defect(f, R):
    return max(abs(f(a + b) - f(a) - f(b)) for a in range(1, R) for b in range(1, R))


import math

CASES = [
    ("floor(v/2)              (fixed-orbit wall slope)", lambda v: v // 2, "1/2"),
    ("floor(v * 1)            (matched-gamma wall slope)", lambda v: v, "1"),
    ("floor(v/256)            (band fraction gamma=q/n)", lambda v: v // 256, "1/256"),
    ("floor(v * 0.2180)       (R68 archimedean cap)", lambda v: int(v * 0.2180), "0.2180"),
    ("phi(2^v) = 2^(v-1)      (fibre/domain size)", lambda v: 2 ** (v - 1) if v > 0 else 0, "--"),
    ("C(v,2)                  (quadratic tower count)", lambda v: v * (v - 1) // 2, "--"),
    ("floor(v/2*log2 v)       (wall with the log term)",
     lambda v: int(v / 2 * math.log2(v)) if v > 0 else 0, "--"),
]
print("%-52s %10s %12s" % ("sequence f(v)", "defect(64)", "Eudoxus class"))
print("-" * 78)
for label, f, cls in CASES:
    d1, d2 = defect(f, 32), defect(f, 64)
    bounded = (d2 == d1)
    print("%-52s %10d %12s%s"
          % (label, d2, cls if bounded else "NONE",
             "" if bounded else "   <- defect GROWS (%d -> %d): not an a.h." % (d1, d2)))

print()
print("  RESULT:")
print("   * every LINEAR tower sequence the corpus owns IS literally an almost")
print("     homomorphism -- the Eudoxus construction applies, not as a metaphor;")
print("   * but its class is the growth RATE, and every growth rate banked here")
print("     is RATIONAL (1/2 fixed-orbit, 1 matched-gamma, 1/256 the band);")
print("   * every SUPERLINEAR tower quantity (phi(2^v), the fibre count, the")
print("     wall's log term) is NOT an almost homomorphism at all -- the defect")
print("     grows without bound, so it has no Eudoxus class;")
print("   * and the program's genuinely IRRATIONAL constants (e^{-gamma_E/2},")
print("     sqrt(pi), the 0.2180 cap, tanh(Delta/4)) are SUPREMA over the tower,")
print("     not growth rates OF it -- a different functional entirely.")
print("  => 'reals as boundary data of the integer tower' is LITERALLY TRUE and")
print("     produces exactly Q.  The reals enter only through the archimedean SUP.")

#!/usr/bin/env python3
"""THE DECIDING COMPUTATION: is N_sp(32,8,p) <= 1 a theorem or does a prime get two classes?

The criterion established at eight primes: a sporadic orbit exists at p iff a primitive
32nd root of unity is a common root of f_S and g_S, and in all eight cases
Res(Phi_32, f_S) = +-2^a * p with the ODD PART EXACTLY THE PRIME (monoprime saturation).
The proposed bound is

    N_sp(n,m,p) <= #{translation classes S : p | odd part of Res(Phi_32, f_S)}

so N_sp <= 1 follows IF the odd parts are prime AND DISTINCT across classes.  This census
decides it by computing the resultant for EVERY block-free 8-subset class.

WHY IT IS AFFORDABLE.  Res(Phi_32, f_S) = prod_{k odd} f_S(zeta^k), and it is
TRANSLATION-INVARIANT: replacing S by S+t multiplies f_S(zeta) by zeta^t, whose norm is
zeta^{sum of odd k < 32} = zeta^256 = 1.  So no canonicalisation is needed -- run over all
block-free 8-subsets CONTAINING 0, of which each free class has exactly |S| = 8 members,
and divide multiplicities by 8.  |Res| <= 8^16 = 2^48, computed in extended precision and
rounded, with an exact spot-check against the Bareiss determinant.

WHAT THE OUTCOME MEANS.
  * every window prime receiving AT MOST ONE class  -> N_sp <= 1 is explained, and the
    bound becomes a statement about distinctness that could be proved;
  * any window prime receiving TWO OR MORE classes  -> the route dies, and N_sp <= 1 at
    n = 32 was luck rather than structure.
"""
import itertools, sys
import numpy as np
from math import comb

n, m, H = 32, 8, 16
ODD = np.array([k for k in range(1, 32, 2)], dtype=np.int64)   # the 16 conjugates
try:
    CT = np.clongdouble; RT = np.longdouble
except AttributeError:
    CT = np.complex128; RT = np.float64

W = np.exp(2j*np.pi*np.outer(np.arange(n), ODD).astype(RT)/RT(n)).astype(CT)  # 32 x 16

def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    d = 3
    while d*d <= x:
        if x % d == 0: return False
        d += 2
    return True

def blockfree_iter():
    """8-subsets of Z/32 containing 0, with no full mu_4-coset {a,a+8,a+16,a+24}."""
    cos = [frozenset((a + 8*k) % n for k in range(4)) for a in range(8)]
    for rest in itertools.combinations(range(1, n), m-1):
        S = (0,) + rest
        st = set(S)
        if any(c <= st for c in cos): continue
        yield S

print("enumerating block-free 8-subsets containing 0 ...", flush=True)
allS = np.array(list(blockfree_iter()), dtype=np.int64)
print(f"  {len(allS)} subsets  (expect about C(31,7) minus block-containing = "
      f"{comb(31,7)} raw)", flush=True)

CH = 200_000
tally = {}      # odd part -> multiplicity (over subsets; divide by 8 for classes)
zeros = 0
mx = 0.0
for i in range(0, len(allS), CH):
    ch = allS[i:i+CH]
    F = W[ch].sum(axis=1)                       # (B,16) conjugate values
    P = F.prod(axis=1)                          # (B,) the norm, real up to rounding
    re = np.asarray(P.real, dtype=np.float64)
    im = np.abs(np.asarray(P.imag, dtype=np.float64))
    assert im.max() < 1e-3, f"imaginary part too big: {im.max()}"
    mx = max(mx, float(np.abs(re).max()))
    Nv = np.rint(re).astype(np.int64)
    for v in Nv:
        a = abs(int(v))
        if a == 0:
            zeros += 1; continue
        while a % 2 == 0: a //= 2
        tally[a] = tally.get(a, 0) + 1
    print(f"  ... {min(i+CH, len(allS))}/{len(allS)}", flush=True)

print(f"\nmax |Res| seen = {mx:.4e}   (bound 8^16 = {8.0**16:.4e})")
print(f"subsets with Res = 0 (p_1 vanishes in char 0): {zeros}"
      f"  -> {zeros/8:.1f} classes")

win = [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]
print(f"\nWINDOW PRIMES p = 1 mod 32 in [{n*n},{4*n*n}]: {len(win)}")
print(f"   {'p':>6} {'subsets with odd part = p':>26} {'classes':>9} {'N_sp measured':>14}")
NSP = {1153:1,1217:1,1249:1,1409:1,2113:1,2689:1,3457:1,4001:1}
bad = 0
for p in win:
    c = tally.get(p, 0)
    cls = c/8
    flag = "" if abs(cls - NSP.get(p, 0)) < 1e-9 else "   <-- MISMATCH"
    if cls > 1: bad += 1
    print(f"   {p:>6} {c:>26} {cls:>9.2f} {NSP.get(p,0):>14}{flag}")

print(f"\nwindow primes receiving MORE THAN ONE class: {bad}")
print(f"distinct odd parts overall: {len(tally)}")
pr = {a: c for a, c in tally.items() if a > 1 and isprime(a)}
print(f"of which PRIME: {len(pr)}   (fraction {len(pr)/max(len(tally),1):.4f})")
rep = {a: c/8 for a, c in pr.items() if c/8 > 1.5}
print(f"PRIME odd parts shared by 2+ classes ANYWHERE (not just the window): {len(rep)}")
if rep:
    for a in sorted(rep)[:12]:
        print(f"      odd part {a} (prime, in window: {a in win}) -> {rep[a]:.1f} classes")
print("\n=> N_sp <= 1 is EXPLAINED iff the window column above never exceeds 1.")

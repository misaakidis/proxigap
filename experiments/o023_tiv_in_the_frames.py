"""O023 — TIV read in the chart's own frames: p/v (angular/radial), rings, eigen,
determinant, ANF.  The finding is one sentence: TIV IS ODD, AND EVERY INVARIANT
IS EVEN.

 RADIAL (v)   BLIND, 0/4.  v(e1,e2,e3) = (16, 0, 32) on BOTH halves of every
              doublet, and identically across all four.  Valuations cannot see it.
 ANGULAR (p)  SEES IT, but only as a RELATIVE SIGN.  The bispectrum
              B(j,k) = hat S(j) hat S(k) conj(hat S(j+k)) is rotation- AND
              <3>-invariant (checked), Im B is NON-ZERO (120 values), and under
              the antipode Im B NEGATES EXACTLY (4/4).  But the sorted multiset of
              Im B is symmetric about 0, so ANY unordered signature throws the
              sign away: separates 0/4.
 RINGS        The antipode is the ring automorphism x -> x^{-1}.
              Aut(R_h) = (Z/h)^x, the sampler is <3> = ker chi_(-2), so
              TIV = the class in Aut(R_h)/<3> = Z/2.
 EIGEN        The spectrum reflects j -> -j; |hat S(j)| is preserved, so
              eigen-MAGNITUDES are blind.  Only phase-relative data sees it.
 DETERMINANT  -1 acts by a COORDINATE PERMUTATION and det mod 2 is
              permutation-invariant, so NO DETERMINANTAL CERTIFICATE CAN EVER SEE
              TIV.  A structural no-go, not a measurement -- and it explains
              S089's matching-parity route being blind by construction.
 ANF          WITHDRAWN (mine): ANF weight/degree appeared to separate 3/4, but it
              is NOT rotation-invariant, so the figure is meaningless.

WHY EVERYTHING IS BLIND, in one line: any function of a single configuration that
is invariant under the full isometry group is even, and the group CONTAINS -1.
TIV is not a function of one configuration -- it is a relative sign between the
two halves of a doublet.  A TORSOR, WITH NO CANONICAL ZERO.  That is exactly the
corpus's own language: "Q is a nontrivial torsor section" (SAFETY.md), "TIV is the
gauge group of the kill layer" (S089).

Run: python3 experiments/o023_tiv_in_the_frames.py
"""
_ANGULAR_NOTE = """The ANGULAR frame, done correctly.

Under rotation S -> S+r,  hat S(j) -> zeta^{jr} hat S(j).  So orbit sums of Im are
NOT rotation-invariant (my previous candidate -- withdrawn).  The classical
rotation-invariant that still sees handedness is the BISPECTRUM

    B(j,k) = hat S(j) hat S(k) conj( hat S(j+k) )

which is rotation-INVARIANT (the phases cancel) and, under S -> -S, conjugates:
Im B flips sign.  It is the standard chirality detector.  Test it, and first
CHECK every statistic for rotation-invariance before using it."""
import sys, cmath, math
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o016_census32 import census32
H=32
MEM=census32()
samp=set(); x=1
for _ in range(H): samp.add(x); x=(3*x)%H
def act(S,a,b): return tuple(sorted(set((a*s+b)%H for s in S)))
seen,so=set(),[]
for S in MEM:
    if S in seen: continue
    o={act(S,a,b) for a in samp for b in range(H)}
    seen|=o; so.append(sorted(o))
where={S:i for i,o in enumerate(so) for S in o}
dbl=[(i,where[act(so[i][0],H-1,0)]) for i in range(len(so)) if where[act(so[i][0],H-1,0)]>i]

def hat(S):
    return [sum(cmath.exp(2j*math.pi*j*s/H) for s in S) for j in range(H)]
def bisp(S):
    h=hat(S)
    return {(j,k): h[j]*h[k]*h[(j+k)%H].conjugate() for j in range(H) for k in range(H)}
def bkey(S):
    "a <3>- and rotation-invariant signature: sorted Im(B) over <3>-orbits of (j,k)"
    B=bisp(S)
    vals=sorted(round(B[(j,k)].imag,5) for j in range(H) for k in range(H))
    return tuple(vals)

# rotation-invariance check FIRST
S0=so[0][0]
rot_ok = all(bkey(act(S0,1,r))==bkey(S0) for r in (1,3,7))
dil_ok = all(bkey(act(S0,a,0))==bkey(S0) for a in samp)
print(f"bispectrum signature: rotation-invariant {rot_ok}; <3>-invariant {dil_ok}")

sep=0
for i,j in dbl:
    A,B=so[i][0],so[j][0]
    ka,kb=bkey(A),bkey(B)
    # conjugation-odd: the multiset of Im should negate
    negk=tuple(sorted(-v+0.0 for v in ka))
    sep += (ka!=kb)
    nz=sum(1 for v in ka if abs(v)>1e-6)
    print(f"  doublet({i},{j}) mass {len(A)}: Im-bispectrum separates={ka!=kb}"
          f"  |{{Im B != 0}}|={nz}  b == -a? {kb==negk}")
print(f">>> the Im-bispectrum separates {sep}/{len(dbl)} doublets")

assert rot_ok and dil_ok
assert sep == 0                     # unordered signatures lose the sign
print("\nall assertions passed.")

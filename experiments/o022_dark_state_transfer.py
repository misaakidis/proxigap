"""O022 — why the dark-state formalism transfers, or not.

VERDICT: the SHAPE transfers (Fredholm: inhomogeneous solvability plus an explicit
obstruction space); the CRITERION does not (kernel/commutant); and even the
obstruction SPACE is not the one the corpus's physics section names.

  DARK STATE (physics)     a KERNEL vector of the coupling; count |n_g - n_e| by
                           rank-nullity; "no dark state <=> trivial commutant".
  DARKNESS (ours)          t in im(A): a COKERNEL CLASS (SAFETY.md 5, "the kill
                           is a cokernel class").  DUAL QUESTIONS.

MEASURED HERE:
 (1) dim ker A is NEVER 0 -- it is in [2,7] on all 656 (S035's window).  So
     irreducibility never holds, and the criterion would predict a dark state on
     every member.  DARK MEMBERS: 0/656.  The criterion fails 656/656.
 (2) The obstruction space matters.  S122's Fredholm alternative is for
     K = sigma_3 - 1, whose cokernel is free on <3>-ORBITS.  Applied to OUR
     operator A, <3>-orbit-sum functionals certify only 255/656 -- and the
     corpus's own richer class certificate is banked INCOMPLETE (R694/R699: no
     firing orbit on 62/656 at h = 32).  The 2-POWER COSET SUMS (O012's fold
     functionals) certify 656/656.

 => THE RIGHT OBSTRUCTION SPACE IS THE FOLD, NOT THE SAMPLER.  The dark-state
    dictionary points at the sampler's cokernel; safety lives in the fold's.

Note on scope: the <3>-orbit-sum family tested here is NARROWER than S112's class
certificate (a system of triple-sum-count congruences per class), so 255/656 is
this family's figure, not a restatement of the banked 62/656 failures.

Run: python3 experiments/o022_dark_state_transfer.py
"""
_OLD = """WHY THE DARK-STATE FORMALISM TRANSFERS, OR NOT.

Physics (Morris-Shore; Evans 1977 / Frigerio 1978, the one actionable import of
notes/LITREVIEW_physics_20260831):
    a DARK STATE is a KERNEL vector of the coupling; the count is |n_g - n_e| by
    rank-nullity; and "NO DARK STATE <=> TRIVIAL COMMUTANT" (irreducibility).

Ours (SAFETY.md 5): "the kill is a COKERNEL CLASS"; darkness is
    t in im(A)      -- an INHOMOGENEOUS solvability question.

Those are dual questions.  Test both directions on the full census."""
import sys
from collections import Counter
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o016_census32 import census32
from o012_the_minor import system, fold1
from o015_cross_check import in_span
H = 32
MEM = census32()
samp=set(); x=1
for _ in range(H): samp.add(x); x=(3*x)%H

def rank2(vs):
    piv=[]
    for v in vs:
        for p in piv: v=min(v,v^p)
        if v: piv.append(v)
    return len(piv)

# --- 1. the KERNEL side: is the "commutant" ever trivial?
kd=Counter(); dark=0
for S in MEM:
    t,cols=system(S,H)
    kd[len(cols)-rank2(list(cols))]+=1
    dark += in_span(t,cols)
print(f"1. dim ker A spectrum: {dict(sorted(kd.items()))}   min = {min(kd)}")
print(f"   kernel NEVER trivial: {sum(c for k,c in kd.items() if k>0)}/{len(MEM)}")
print(f"   yet DARK members: {dark}/{len(MEM)}")
print(f"   => 'nontrivial kernel => a dark state exists' FAILS {len(MEM)}/{len(MEM)}")

# --- 2. the COKERNEL side: which functionals actually certify?
#     (a) <3>-orbit sums (S122's Fredholm obstruction space for K = sigma_3 - 1)
orb=[]; seen=set()
for s in range(H):
    if s in seen: continue
    o=set()
    y=s
    for _ in range(H):
        o.add(y); y=(3*y)%H
    seen|=o; orb.append(sum(1<<i for i in o))
#     (b) 2-power coset sums = the fold functionals (O012)
cos=[]
for k in range(1,6):
    m=H>>k
    for s in range(m):
        cos.append(sum(1<<(s+j*m) for j in range(1<<k)))
def certifies(lam, t, cols):
    return all(bin(lam & c).count("1")%2==0 for c in cols) and bin(lam & t).count("1")%2==1
a=b=0
for S in MEM:
    t,cols=system(S,H)
    a += any(certifies(L,t,cols) for L in orb)
    b += any(certifies(L,t,cols) for L in cos)
print(f"2. certifying functionals on the census:")
print(f"   <3>-orbit sums  (S122's Fredholm obstruction) : {a}/{len(MEM)}")
print(f"   2-power coset sums (O012's fold functionals)  : {b}/{len(MEM)}")
print(f"   #<3>-orbits = {len(orb)}, #2-power coset sums = {len(cos)}")

assert min(kd) >= 2 and dark == 0
assert b == len(MEM) and a < len(MEM)
print("\nall assertions passed.")

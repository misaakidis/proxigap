#!/usr/bin/env python3
"""R214 -- the ergodic hypothesis, physics half.  The two ultrametricities."""
from itertools import combinations
n=16
def v2(k,n): return n.bit_length()-1 if k%n==0 else ((k&-k).bit_length()-1)
def depth(A,B,n):
    """nu(A,B) = max a such that A symdiff B is a union of mu_{2^a}-cosets."""
    S=set(A)^set(B)
    if not S: return n.bit_length()-1
    best=0
    for a in range(0, n.bit_length()):
        m=1<<a
        cos={}
        for x in S: cos.setdefault(x%m,0); cos[x%m]+=1
        if all(c==n//m for c in cos.values()) and len(cos)*(n//m)==len(S): best=a
    return best
print("="*74); print("R214 -- THE TWO ULTRAMETRICITIES"); print("="*74)
print("""
  THE BANKED PAIR, RE-CHECKED RATHER THAN QUOTED:
    (i) THE DOMAIN is ultrametric -- past cones are nested or disjoint,
        never partially overlapping (R160/past-cone row, 0 violations).
    (ii) THE OVERLAPS are provably NOT ultrametric -- explicit 3-subset
        counterexample (NOGLASS.DEFICIT.THIRTYTWO), and ultrametricity
        IS the glass signature, so its ABSENCE is what makes the crystal
        provably not a glass.
""")
# (i) domain: balls mu_{2^a} are nested
print("  (i) DOMAIN BALLS mu_{2^a} AT n=16, nested-or-disjoint check:")
balls=[]
for a in range(0,5):
    m=1<<a
    for r in range(m): balls.append(frozenset(x for x in range(n) if x%m==r))
bad=0
for X,Y in combinations(set(balls),2):
    if X&Y and not (X<=Y or Y<=X): bad+=1
print(f"      {len(set(balls))} balls, partially-overlapping pairs: {bad}  -> "
      f"{'ULTRAMETRIC' if bad==0 else 'NOT'}")
# (ii) overlaps: search a 3-subset ultrametric violation
print("\n  (ii) OVERLAP ULTRAMETRICITY, searched over 3-subset triples (t=4):")
subs=list(combinations(range(n),4))[:400]
viol=None
for A,B,C in combinations(subs[:60],3):
    d1,d2,d3=len(set(A)&set(B)),len(set(B)&set(C)),len(set(A)&set(C))
    # ultrametric on overlaps: the two smallest of the three must be EQUAL
    s=sorted([d1,d2,d3])
    if s[0]!=s[1]:
        viol=(A,B,C,d1,d2,d3); break
print(f"      violation found: {viol is not None}")
if viol:
    A,B,C,d1,d2,d3=viol
    print(f"      A={A} B={B} C={C}")
    print(f"      |A^B|={d1} |B^C|={d2} |A^C|={d3} -- two smallest differ,")
    print("      so the overlaps are NOT ultrametric.  CONFIRMS the banked")
    print("      3-subset counterexample's shape.")
print("""
  SO THE TWO ULTRAMETRICITIES ARE BOTH REAL AND THEY ARE DIFFERENT
  OBJECTS: the DOMAIN carries one (a chain of subgroups) and the OVERLAP
  STRUCTURE provably lacks one (the glass signature).  A round that
  quoted "the crystal is ultrametric" for the glass question would be
  quoting the wrong ultrametricity -- the two-level error in its
  sharpest available form, since here BOTH statements are true of the
  same object about DIFFERENT structures on it.
""")

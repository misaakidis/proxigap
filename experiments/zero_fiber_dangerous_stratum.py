"""Direct search of the dangerous stratum, at parameters where it is EXPECTED.

A P1-breaking subset is mu_e-invariant with 1 < e <= w, lies in the fiber over 0,
and is NOT mu_{d0}-invariant (else it is condensate).  Such subsets number at most
C(s/e, j/e) -- tiny -- so we enumerate the stratum directly instead of the whole
fiber.  This reaches (s,j) where the full fiber is out of range.

Heuristic expectation: the stratum has C(s/e,j/e) members, p_i is automatic for
e ndvd i, leaving ~ floor(w/e) conditions mod p, so
      expected dangerous ~ C(s/e,j/e) / p^{floor(w/e)}  -  (char-0 solutions).
We choose parameters making that >> 1.  If none are found there, P1 is
structural, not a small-parameter artifact.
"""
import sys; sys.path.insert(0,'experiments')
from gas_at_zero_quantization import mu, d0
from itertools import combinations
from math import comb

def search(s,j,w,p,e):
    """enumerate mu_e-invariant j-subsets; report those in fiber(0) that are NOT
       mu_{d0}-invariant."""
    if j % e or s % e: return None
    M = mu(p,s); zeta = M[1]
    g = pow(zeta, s//e, p)                     # generator of mu_e
    # coset representatives: mu_s / mu_e  has s/e cosets
    seen=set(); reps=[]
    for a in M:
        if a in seen: continue
        orb={ (a*pow(g,k,p))%p for k in range(e) }
        seen |= orb; reps.append(sorted(orb))
    assert len(reps)==s//e
    d = d0(s,j,w)
    found=[]; total=0
    for C in combinations(range(len(reps)), j//e):
        S=[x for i in C for x in reps[i]]; total+=1
        if all(sum(pow(a,i,p) for a in S)%p==0 for i in range(1,w+1)):
            Ss=set(S)
            bigger = False
            if d:
                gd = pow(zeta, s//d, p)
                bigger = all((gd*a)%p in Ss for a in Ss)
            if not bigger: found.append(tuple(sorted(S)))
    return total, len(found), found[:2], d

print(f"{'s':>4}{'j':>3}{'w':>3}{'p':>6}{'e':>3}{'stratum':>9}{'expect':>9}{'DANGEROUS':>11}")
tot_bad=0
# feasibility gate: stratum size C(s/e, j/e) must be enumerable.
CASES=[(32,16,2,97,2),(32,16,2,193,2),(32,12,2,97,2),(32,20,2,97,2),
       (32,16,3,97,2),(32,16,4,97,2),(32,24,2,97,2),(32,16,4,97,4),
       (32,20,4,193,4),(32,8,2,17,2),(32,12,2,193,2),(32,16,2,449,2),
       (64,16,2,193,2),(64,16,3,449,2),(64,12,2,193,2),(64,20,2,193,2)]
CASES=[c for c in CASES if comb(c[0]//c[4], c[1]//c[4]) <= 20_000_000]
print("cases after feasibility gate:", len(CASES), flush=True)
for (s,j,w,p,e) in CASES:
    if (p-1)%s or e>w: continue
    r=search(s,j,w,p,e)
    if r is None: continue
    total,nbad,ex,d = r
    exp = total / p**(w//e)
    tot_bad += nbad
    print(f"{s:>4}{j:>3}{w:>3}{p:>6}{e:>3}{total:>9}{exp:>9.1f}{nbad:>11}"
          + (f"  e.g. {ex[0][:6]}..." if nbad else ""), flush=True)
print()
print("TOTAL dangerous subsets found:", tot_bad,
      "->", "P1 FALSIFIED" if tot_bad else "P1 survives where it was expected to fail")

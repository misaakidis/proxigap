"""The z=0 fiber decomposes recursively by stabiliser.

CLAIM (structural, not statistical).  For M subset of mu_s with stabiliser
exactly mu_e, write M = union of b_l mu_e and c_l = b_l^e in mu_{s/e}.  Then
p_i(M) = 0 automatically when e ndvd i, and for i = e*t,
        p_{et}(M) = e * sum_l c_l^t.
So M lies in fiber(0) for (s,j,w)  <=>  {c_l} lies in fiber(0) for the FOLDED
problem (s/e, j/e, floor(w/e)), and stab(M) = mu_e <=> stab({c_l}) trivial.

Hence   #{M : stab = mu_e}  =  #{trivial-stabiliser members of fiber(0) of the
folded problem}, and

   X(0; s,j,w) = sum_{e | gcd(j,s)}  T(s/e, j/e, floor(w/e))

with T = count of trivial-stabiliser members.  Condensate = the e >= d0 part,
where floor(w/e) = 0 so every subset qualifies.

This script CHECKS that identity against direct enumeration.
"""
import sys; sys.path.insert(0,'experiments')
from gas_at_zero_quantization import mu
from itertools import combinations
from math import comb

def fiber_by_stab(s,j,w,p):
    """returns dict e -> #{M subset mu_s, |M|=j, p_1..p_w=0 mod p, stab(M)=mu_e}"""
    M = mu(p,s); zeta = M[1]; out={}
    for S in combinations(M,j):
        if any(sum(pow(a,i,p) for a in S)%p for i in range(1,w+1)): continue
        Ss=set(S); e=1
        for d in (x for x in range(2,s+1) if s%x==0):
            g=pow(zeta,s//d,p)
            if all((g*a)%p in Ss for a in Ss): e=max(e,d)
        out[e]=out.get(e,0)+1
    return out

def T(s,j,w,p):
    """trivial-stabiliser members of fiber(0) for (s,j,w)"""
    if j>s: return 0
    return fiber_by_stab(s,j,w,p).get(1,0)

informative = 0
vacuous = 0
print("checking  #{stab = mu_e}  ==  T(s/e, j/e, floor(w/e))\n")
print(f"{'s':>4}{'j':>3}{'w':>3}{'p':>6}{'e':>3}{'observed':>10}{'predicted':>11}  ok")
bad=[]
for (s,j,w,p) in [(16,8,2,17),(16,8,1,97),(16,6,1,97),(16,10,1,193),(16,4,2,17),
                  (32,6,2,97),(16,12,2,97),(16,8,3,17),(16,10,2,17)]:
    if (p-1)%s: continue
    obs = fiber_by_stab(s,j,w,p)
    for e in sorted(x for x in range(1,s+1) if s%x==0 and j%x==0):
        o = obs.get(e,0)
        pr = T(s//e, j//e, w//e, p)
        ok = (o==pr)
        if not ok: bad.append((s,j,w,p,e,o,pr))
        if o or pr:
            informative += 1
            print(f"{s:>4}{j:>3}{w:>3}{p:>6}{e:>3}{o:>10}{pr:>11}  {'OK' if ok else '*** MISMATCH ***'}")
        else:
            vacuous += 1
print()
print(f"informative strata: {informative}   vacuous (both 0, not shown): {vacuous}")
print("mismatches:", bad if bad else
      ("none, but on 0 informative strata -- NOT evidence" if informative == 0
       else "none -- the recursion is exact"))

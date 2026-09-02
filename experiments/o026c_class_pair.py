"""O026c -- THE SMALLEST BORN OBJECT, DERIVED.  Class u pair, in the halves chart.
The smallest born object: A = [0,n) (full low section), B = {q, q+g}, g a 2-power, h = 2n.
Closed forms in F2[w]/(w^{2n}), u = sigma3(w)/w = 1+w+w^2, c = 2q+g+1 (odd):
  a = w^{n-1},  e2(A) = (y + y^n) w^{n-3},  e3(A) = w^{n-1} u^{-1} + w^{2n-3} + w^{2n-1},
  b = y^q w^g,  e2(B) = y^{2q+g},  O = y^q (w^n + w^{2n-1}) w^{g-2}  => v(O) = n-2+g,
  E = w^{n-1} u^{-1} (1 + u y^c) + w^{2n-3} + w^{2n-1}  => v(E) = n-1+v(1+u y^c),
  1 + u y^c = (c+1) w + C(c,2) w^2 + (C(c,3)+C(c,2)+c) w^3 + ...  => for c odd: v in {2,3}, =2 iff c = 3 mod 4.
Predicted escape depth of the shadow S = (2A u (2B+1)) mod h:  g=2 -> 0,  g=4 -> 5,  g>=8 -> 4.

THE SIGN WORD (top octave W = w^n, mod w^3, n >= 6):  with P the set of signed points of A and eps = [c = 3 mod 4],
  E/W  = (0, eps + |P|, 1 + eps(1+|P|))      -- never 0 mod w^3: the sign word moves digit 1 by |P| and digit 2 by eps|P|,
                                               so it can never clear both (its action on digit 2 is slaved to digit 1);
  O/W  = y^q w^{g-2} + (y^c r + y sigma3(r))  -- = unit (g=2), = w^2 (g=4), = 0 (g>=8) mod w^3.
Hence d* = 0 / 5 / 4 for g = 2 / 4 / >= 8, with d* = 5 exactly on the sign words of one parity of |P| (O026 §1's affine
hyperplane at h = 16).  The seed of the whole kill on this family is that u = sigma3(w)/w = 1+w+w^2 is NOT a rotation y^{-c}
modulo w^4 for odd c: (1 + u y^c)/w = [c=3 mod 4] w + w^2 + ... has digit 2 equal to 1 for every odd c.

Run: python3 experiments/o026c_class_pair.py   (~2 minutes)"""
import sys; sys.path.insert(0,'/home/user/proxigap/experiments')
from o026_radial_escape import dstar
from o026b_spine_defect import ek, depth, superset_zeta, wmul, winv, add, ymul, mul
from collections import Counter
res=Counter(); ok=0; tot=0
for h in (8,16,32,64):
    n=h//2
    for g in [2**j for j in range(1,10) if 2**j < n]:
        for q in range(n):
            A=list(range(n)); B=[q,(q+g)%h]
            S=tuple(sorted([2*x for x in A]+[2*x+1 for x in B]))
            # closed-form pieces
            a=ek(A,1,h); e2A=ek(A,2,h); e3A=ek(A,3,h); b=ek(B,1,h)
            aw=superset_zeta(a,h); assert aw==[0]*(n-1)+[1]+[0]*(h-n)
            y=[0,1]+[0]*(h-2); yn=[0]*h; yn[n]=1
            pred_e2=[0]*h; t=add(y,yn); tw=superset_zeta(t,h)
            # e2(A) = (y+y^n) w^{n-3}
            e2w=superset_zeta(e2A,h); assert e2w==wmul(tw,[0]*(n-3)+[1]+[0]*(h-n+2),h), (h,)
            u=[1,1,1]+[0]*(h-3); ui=winv(u,h)
            e3w=superset_zeta(e3A,h)
            pe3=wmul([0]*(n-1)+[1]+[0]*(h-n),ui,h); pe3[2*n-3]^=1; pe3[2*n-1]^=1
            assert e3w==pe3, (h,g,q)
            E=add(e3A, ymul(mul(a,ek(B,2,h),h),h)); O=add(mul(e2A,b,h), ymul(ek(B,3,h),h))
            c=2*q+g+1
            vE=depth(E,h); vO=depth(O,h)
            C2=(c*(c-1)//2)%2
            assert vO==n-2+g, (h,g,q,vO)
            if n>=8: assert vE==n-1+(2 if C2 else 3), (h,g,q,vE)
            shadow=tuple(sorted(set(x%h for x in S))); d=dstar(shadow,h)[0]; tot+=1; ok += (d=={2:0,4:5}.get(g,4)); res[(h,g,d)]+=1
print("all-plus closed forms (a, e2(A), e3(A), v(E), v(O)) verified;  predicted d* matches:",ok,"/",tot)
print({k:v for k,v in sorted(res.items())})

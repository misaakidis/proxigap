"""O026l -- THE DIGIT LAW for the odd harmonic of the spine defect (proved; 6000/6000).
Digit law for the odd harmonic: with nu = v'(N_A), N_A = a'a'':   gamma(a)_o = [nu even] w'^{nu+1}  (mod w'^{nu+2}).
Derivation: numerator = c'(N_A) + c'(Q)c'(a') + w'a'sigma3'(Q); digit nu+1 gets [nu odd] from c'(w'^nu) (depth nu + 2^{v2(nu)}),
1 from w'N_A, nothing from the rest; dividing by Nm = 1 + [Q unit] w' + ... does not change digit nu+1 since digit nu is 0."""
import sys, random; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, superset_zeta, wmul, gamma
from Elaw import pf
from collections import Counter
random.seed(19)
def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
res=Counter(); ok=tot=0
for H in (16,32,64):
    h=H//2; tries=0
    while tries<2000:
        A=pf(H,random.choice([0.1,0.3,0.5,0.7]))
        if len(A)%2==0 or len(A)<3: continue
        A1=sorted((x//2)%h for x in A if x%2==0); A2=sorted(((x-1)//2)%h for x in A if x%2)
        NA=wmul(superset_zeta(ek(A1,1,h),h), superset_zeta(ek(A2,1,h),h), h); nu=dep(NA)
        if nu>=h-2: continue
        tries+=1
        go=gamma(ek(A,1,H),H)[1::2][:h]
        pred=[0]*h; pred[nu+1]=1-(nu%2)
        tot+=1; ok += (go[:nu+2]==pred[:nu+2]); res[(nu%2, tuple(go[nu:nu+2]))]+=1
print("digit law gamma_o = [nu even] w'^{nu+1} mod w'^{nu+2}:", ok,"/",tot, dict(res))

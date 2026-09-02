"""O026n -- THE ODD-ODD SYSTEM ONE OCTAVE DOWN, CLOSED FORM (exact, 519/519):  (C) + (Ro) + (Re).
Odd-odd system one octave down, closed form.  Claim: the four harmonic equations to depth d are equivalent to
   (C)   gamma(a) = y gamma(b)                      [both harmonics: e mod w'^{ceil}, o mod w'^{floor}]
   (Ro)  E2'_B = N_A + gamma(a)_o                    (mod w'^{floor(m/2)})
   (Re)  E2'_A = y'(N_B + gamma(b)_o)                (mod w'^{ceil(m/2)})
so that m(A,B) = min over the three of their (2*depth or 2*depth+1) failure points.  Verify m computed both ways."""
import sys, random; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, superset_zeta, gamma, wmul
from harmonics import harmonics
from Elaw import pf
from collections import Counter
random.seed(51)
def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
ok=N=0; exc=Counter()
for H in (16,32,64):
    h=H//2; yp=[1,1]+[0]*(h-2); yw=superset_zeta([0,1]+[0]*(H-2),H)
    for _ in range(700):
        A=pf(H,random.choice([0.2,0.4,0.6])); B=pf(H,random.choice([0.2,0.4,0.6]))
        if not A or not B or len(A)%2==0 or len(B)%2==0 or len(A)+len(B)<3: continue
        e2A=superset_zeta(ek(A,2,H),H); e2B=superset_zeta(ek(B,2,H),H); E2=add(e2A,wmul(yw,e2B,H))
        gA=gamma(ek(A,1,H),H); gB=gamma(ek(B,1,H),H)
        m=min(dep(add(E2,gA)), dep(add(E2,wmul(yw,gB,H),H) if False else add(E2,wmul(yw,gB,H))))
        hA=harmonics(A,H); hB=harmonics(B,H)
        ge,go,gbe,gbo=hA['ge'],hA['go'],hB['ge'],hB['go']
        # (C): gamma(a) = y gamma(b): even: ge = gbe + w' gbo ; odd: go = gbe + gbo
        wp=[0,1]+[0]*(h-2)
        dCe=dep(add(ge, add(gbe, wmul(wp,gbo,h)))); dCo=dep(add(go, add(gbe,gbo)))
        dRo=dep(add(hB['E2p'], add(hA['N'], go)))
        dRe=dep(add(add(hA['E2p'],hB['E2p']), add(ge, add(hA['N'], wmul(yp,hB['N'],h)))))   # (Re) even: E2'_A + E2'_B = gamma(a)_e + N_A + y'N_B
        dRe2=dep(add(hA['E2p'], wmul(yp, add(hB['N'], gbo), h)))                                   # (Re') consequence, odd depth
        m2=min(2*dCe, 2*dCo+1, 2*dRo+1, 2*dRe)
        m3=min(2*dCe, 2*dCo+1, 2*dRo+1, 2*dRe2+1)
        N+=1; ok += (m==m2)
        if m!=m2: exc[(H,m,m2)]+=1
        exc[('Re-prime form m3==m',m==m3)]+=1
print("four equations  <=>  (C) + (Ro) + (Re):", ok,"/",N, dict(exc))

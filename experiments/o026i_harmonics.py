"""O026i -- THE ODD-ODD PINCER IN HARMONICS (verified identities), and where it breaks in the deep case.
The odd-odd pincer in harmonics.  R_H = R_h[w]/(w^2 - w'), f = (f_e, f_o) := F(f_e) + w F(f_o).
For an odd set A = 2A' u (2A''+1):  a = (P, Q) with P = a'+a'', Q = a'';  e2(A) = (M_A, N_A), M_A = E2'_A + a'a'', N_A = a'a''.
  gamma(a)_e = Nm + [P s3(P) + w' s3(Q)(P + y' Q)] / Nm,   gamma(a)_o = [Q s3(P) + P s3(Q) + w' (P+Q) s3(Q)] / Nm,   Nm = P^2 + w' Q^2.
E2 = (M_A + M_B + w' N_B,  N_A + M_B + N_B) and M_B + N_B = E2'_B.   y gamma(b) = (g_e + w' g_o, g_e + g_o).
Pincer to depth m <=> even eqs mod w'^{ceil(m/2)}, odd eqs mod w'^{floor(m/2)}:
  (1e) M_A + M_B + w'N_B = gamma(a)_e     (1o) N_A + E2'_B = gamma(a)_o
  (2e) M_A + M_B + w'N_B = g_e + w' g_o   (2o) N_A + E2'_B = g_e + g_o
Verify the identities, then for deep odd-odd pairs (t >= 4) record which equation fails first and where relative to the sub-half depths."""
import sys, random; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, mul, ymul, superset_zeta, gamma, wmul, winv, sigma3
from collections import Counter
random.seed(5)
def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
def wpoly(f,n): return superset_zeta(f,n)
def split(fw,H):   # w-digit vector at H -> (even, odd) w'-digit vectors at h
    h=H//2; return fw[0::2][:h], fw[1::2][:h]
def wdiv(u,v,n):   # u/v for v a unit, in w-basis
    return wmul(u,winv(v,n),n)
def pf(n,p):
    X=[x for x in range(n) if random.random()<p]
    return [x for x in X if (x+n//2)%n not in X or x<(x+n//2)%n]
def halves(A,H):
    h=H//2; return sorted((x//2)%h for x in A if x%2==0), sorted(((x-1)//2)%h for x in A if x%2)
def harmonics(A,H):
    h=H//2; A1,A2=halves(A,H)
    a1=wpoly(ek(A1,1,h),h); a2=wpoly(ek(A2,1,h),h)
    P=add(a1,a2); Q=a2
    wp=[0,1]+[0]*(h-2); yp=[1,1]+[0]*(h-2)
    Nm=add(wmul(P,P,h), wmul(wp,wmul(Q,Q,h),h))
    s3=lambda f: wpoly(sigma3(superset_zeta(f,h),h),h)   # sigma3 in w-basis via x-basis
    sP,sQ=s3(P),s3(Q)
    ge=add(Nm, wdiv(add(wmul(P,sP,h), wmul(wp,wmul(sQ,add(P,wmul(yp,Q,h)),h),h)), Nm,h))
    go=wdiv(add(add(wmul(Q,sP,h), wmul(P,sQ,h)), wmul(wp,wmul(add(P,Q),sQ,h),h)), Nm,h)
    E2p=wpoly(add(ek(A1,2,h), ymul(ek(A2,2,h),h)),h); prod=wmul(a1,a2,h)
    return dict(P=P,Q=Q,M=add(E2p,prod),N=prod,E2p=E2p,ge=ge,go=go)
ok=0; N=0; stats=Counter(); rel=Counter()
for H in (32,64):
    h=H//2; wp=[0,1]+[0]*(h-2)
    tries=0
    while tries<1500:
        A=pf(H,random.choice([0.1,0.3,0.5])); B=pf(H,random.choice([0.1,0.3,0.5]))
        if len(A)%2==0 or len(B)%2==0 or len(A)+len(B)<3: continue
        tries+=1
        hA=harmonics(A,H); hB=harmonics(B,H)
        # verify harmonic identities against direct computation
        gA=gamma(ek(A,1,H),H); e2A=wpoly(ek(A,2,H),H)
        ge,go=split(gA,H); me,mo=split(e2A,H)
        N+=1; ok += (ge==hA['ge'] and go==hA['go'] and me==hA['M'] and mo==hA['N'])
        # matching depth and the four equations
        yw=wpoly([0,1]+[0]*(H-2),H)
        E2=add(e2A, wmul(yw,wpoly(ek(B,2,H),H),H)); gB=gamma(ek(B,1,H),H)
        m=min(dep(add(E2,gA)), dep(add(E2,wmul(yw,gB,H))))
        t=min(dep(e2A), dep(wpoly(ek(B,2,H),H)))
        if t<4: continue
        M_A,N_A,M_B,N_B,E2pB=hA['M'],hA['N'],hB['M'],hB['N'],hB['E2p']
        gbe,gbo=hB['ge'],hB['go']
        lhs_e=add(add(M_A,M_B), wmul(wp,N_B,h)); lhs_o=add(N_A,E2pB)
        d1e=dep(add(lhs_e,hA['ge'])); d1o=dep(add(lhs_o,hA['go']))
        d2e=dep(add(lhs_e, add(gbe, wmul(wp,gbo,h)))); d2o=dep(add(lhs_o, add(gbe,gbo)))
        # m in w-digits = min(2*d_e, 2*d_o+1) over the two sides
        assert m==min(2*d1e,2*d1o+1,2*d2e,2*d2o+1), (m,d1e,d1o,d2e,d2o)
        first=min([('1e',2*d1e),('1o',2*d1o+1),('2e',2*d2e),('2o',2*d2o+1)], key=lambda x:x[1])[0]
        vM=min(dep(M_A),dep(M_B)); vN=min(dep(N_A),dep(N_B))
        stats[(H, first, m-t)]+=1
        # relative position: failing odd eq digit vs v'(N) ; failing even eq digit vs v'(M)
        rel[(first, 'd_o - vN' if first[1]=='o' else 'd_e - vM', (d1o if first=='1o' else d2o if first=='2o' else d1e if first=='1e' else d2e) - (vN if first[1]=='o' else vM))]+=1
print("harmonic identities gamma(a)=(ge,go), e2(A)=(M,N):", ok,"/",N)
print("deep odd-odd pairs (t>=4): (H, first failing eq, m-t) ->", dict(sorted(stats.items())))
print("failing digit relative to the sub-half depth (vN = min v'(a'a''), vM = min v'(M)):", dict(sorted(rel.items(), key=str)))

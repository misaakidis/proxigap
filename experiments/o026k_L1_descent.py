"""O026k -- THE L1 DESCENT: the reflection e3(B) = y^-1 b e2(A) through the tower is a TWISTED pincer one octave down.
L1 descent.  Odd-odd halves A, B at conductor H; reflection  e3(B) = y^{-1} b e2(A)  (mod w^k)  in harmonics at h = H/2:
   even:  y'(EE'_B + OO'_B) = P_B M_A + w'(Q_B N_A + P_B N_A + Q_B M_A)          (mod w'^{ceil(k/2)})
   odd :  y' OO'_B          = P_B E2'_A + Q_B M_A + w' Q_B N_A                  (mod w'^{floor(k/2)})
with OO'_B = b''(y' gamma'(b'') + E2'_B), EE'_B + OO'_B = P_B E2'_B + N'(b') + y' N'(b''), P_B = b'+b'', Q_B = b''.
When b'' is a unit the odd line reads   y'(y' gamma'(b'') + E2'_B) = (b'/b'') E2'_A + y' N_A.
Verify the two harmonic identities exactly (as identities in R_h, i.e. the split of y^{-1} b e2(A) and of e3(B))."""
import sys, random; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, superset_zeta, wmul, winv, sigma3, gamma
from Elaw import gam_general, s3w, pf
random.seed(3)
def halves(X,H):
    h=H//2; return sorted((x//2)%h for x in X if x%2==0), sorted(((x-1)//2)%h for x in X if x%2)
ok=N=0; ok2=N2=0
for H in (16,32,64):
    h=H//2; wp=[0,1]+[0]*(h-2); yp=[1,1]+[0]*(h-2); yinv=winv(yp,h)
    for _ in range(600):
        A=pf(H,random.choice([0.2,0.4,0.6])); B=pf(H,random.choice([0.2,0.4,0.6]))
        if not A or not B or len(A)%2==0 or len(B)%2==0: continue
        A1,A2=halves(A,H); B1,B2=halves(B,H)
        z=lambda S,k: superset_zeta(ek(S,k,h),h)
        a1,a2,b1,b2=z(A1,1),z(A2,1),z(B1,1),z(B2,1)
        PB=add(b1,b2); QB=b2; NA=wmul(a1,a2,h)
        E2A=add(z(A1,2), wmul(yp,z(A2,2),h)); MA=add(E2A,NA); E2B=add(z(B1,2), wmul(yp,z(B2,2),h))
        # direct: y^{-1} b e2(A) and e3(B) at conductor H, split into harmonics
        yH=winv(superset_zeta([0,1]+[0]*(H-2),H),H)
        lhs=wmul(wmul(yH, superset_zeta(ek(B,1,H),H),H), superset_zeta(ek(A,2,H),H),H)
        le,lo=lhs[0::2][:h], lhs[1::2][:h]
        e3B=superset_zeta(ek(B,3,H),H); re,ro=e3B[0::2][:h], e3B[1::2][:h]
        # predicted harmonics of y^{-1} b e2(A): (P_B M_A + w'(Q_B N_A + P_B N_A + Q_B M_A), P_B E2'_A + Q_B M_A + w' Q_B N_A) / y'
        pe=wmul(add(wmul(PB,MA,h), wmul(wp, add(add(wmul(QB,NA,h),wmul(PB,NA,h)),wmul(QB,MA,h)),h)), yinv,h)
        po=wmul(add(add(wmul(PB,E2A,h), wmul(QB,MA,h)), wmul(wp,wmul(QB,NA,h),h)), yinv,h)
        N+=1; ok += (le==pe and lo==po)
        # predicted harmonics of e3(B): (P_B E2'_B + N'(b') + y'N'(b''), b''(y' gamma'(b'') + E2'_B))
        def Np(x): return add(wmul(x,wmul(x,x,h),h), s3w(x,h))
        Ee=add(wmul(PB,E2B,h), add(Np(b1), wmul(yp,Np(b2),h)))
        gb2=gam_general(b2,h) if any(b2) else [0]*h
        Oo=wmul(b2, add(wmul(yp,gb2,h), E2B),h) if any(b2) else [0]*h
        N2+=1; ok2 += (re==Ee and ro==Oo)
print("harmonics of y^-1 b e2(A):", ok,"/",N, "   harmonics of e3(B) = (P E2' + N'(b') + y'N'(b''), b''(y'gamma'(b'')+E2')):", ok2,"/",N2)

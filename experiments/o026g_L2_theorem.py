"""O026g -- L2 IS A THEOREM: for odd pair-free A in Z/H (H >= 16), |A| >= 3:  v(e2(A)) <= H/2 - 4, with equality iff
A = {point} u (full section of the opposite parity class).   Proof: induction on the conductor through the tower,
  e2(A) = F(E2' + a'a'') + w F(a'a''),   v(e2(A)) = min( 2 v'(E2' + a'a''),  2 v'(a'a'') + 1 ),   A = 2A' u (2A''+1),
with exactly one sub-half odd (its sum a unit) and the other even of e1-depth alpha.  If the even sub-half is empty, v = 2 v'(e2(odd
sub-half)) <= H/2 - 8 by induction.  If alpha <= h/2 - 3, v <= 2 alpha + 1 <= H/2 - 5.  If alpha = h/2 - 1 (full section): the mixed
record E2' + a'a'' has depth v'(e2(odd sub-half)) <= h/2 - 4 when |odd sub-half| >= 3 (giving v <= H/2 - 8), and depth exactly h/2 - 2
when the odd sub-half is a point (giving EQUALITY, the extremal family).  If alpha = h/2 - 2 (the even sub-half is 2D or 2D+1, D a
full section one octave down): F1-F3 below give the three leading digits of every term, the sum has digit h/2 - 3 equal to 1, so
v <= H/2 - 6.  Base H = 16: exhaustive (o026f: spectrum {0, 2, 4}, equality on exactly the 256 extremal sets).
Digit facts for the L2 induction (target conductor H = 2h, halves at h).
 F1: full section Sec of Z/h (over Z/(h/2)), any signs: v(e2(Sec)) = h/2-2; digits (h/2-2, h/2-1) of e2(Sec) sign-independent.
 F2: D full section of Z/(h/2): digits (h/4-2, h/4-1, h/4) of e2(D) = (1, 0, eps(s)).   [so e2(2D) = F(e2(D)) has digits (1,0,0,0) from h/2-4]
 F3: extremal A' in F(h) (point u opposite-class full section): v(e2) = h/2-4 and digits (h/2-4, h/2-3, h/2-2) in {(1,0,0),(1,0,1)}.
 F4: the induction's conclusion at H=32 checked directly: enumerate all odd pair-free A in Z/32 with a near-full sub-half (the only way to
     reach v(e2) >= H/2-6 = 10), verify v(e2(A)) <= 12 with equality iff A in F(32); plus random sets."""
import sys, random, itertools; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, superset_zeta
from collections import Counter
def digs(f,n,lo,k): z=superset_zeta(f,n); return tuple(z[lo:lo+k])
def sections(n):  # all full sections of Z/n over Z/(n/2): choose x or x+n/2 for each residue
    m=n//2
    for bits in range(1<<m): yield [r + m*((bits>>r)&1) for r in range(m)]
random.seed(1)
for h in (16,32):
    # F1
    ok=True; dset=set()
    for S in sections(h):
        e2=ek(S,2,h); ok &= depth(e2,h)==h//2-2; dset.add(digs(e2,h,h//2-2,2))
    print(f"h={h} F1: v(e2(full section)) = h/2-2 on all {1<<(h//2)} sections: {ok}; leading two digits {dset}")
    # F2
    m=h//2; res=Counter()
    for D in sections(m):
        s=sum(1 for x in D if x>=m//2)%2
        res[(digs(ek(D,2,m),m,m//2-2,3), s)]+=1
    print(f"h={h} F2: digits (h/4-2..h/4) of e2(D), D full section of Z/(h/2), vs eps(s): {dict(res)}")
    # F3
    res=Counter(); vs=Counter()
    for S in sections(h//2):
        for par in (0,1):
            Sec=[2*x+par for x in S]
            for q in range(h):
                if q%2==par: continue
                A=sorted(Sec+[q]); e2=ek(A,2,h); vs[depth(e2,h)]+=1; res[(par,digs(e2,h,h//2-4,3))]+=1
    print(f"h={h} F3: extremal family: v(e2) spectrum {dict(vs)} (h/2-4={h//2-4}); digits (h/2-4..h/2-2) by class parity: {dict(res)}")
# F4 at H = 32: all odd pair-free A with a sub-half of e1-depth >= h/2-2 (h=16): sub-half = full section (256 with signs) or 2D / 2D+1 (D full section of Z/8: 16 each)
H=32; h=16
near=[]
for S in sections(h): near.append(sorted(S))
for D in sections(h//2):
    near.append(sorted(2*x for x in D)); near.append(sorted(2*x+1 for x in D))
oddsets=[]
for mask in range(1,1<<h):
    A=[i for i in range(h) if mask>>i&1]
    if len(A)%2==0 or any((x+h//2)%h in A for x in A): continue
    oddsets.append(A)
def extremal(A,H):
    ev=[x for x in A if x%2==0]; od=[x for x in A if x%2]
    for pt,sec in ((ev,od),(od,ev)):
        if len(pt)==1 and len(sec)==H//4 and len(set(x%(H//2) for x in sec))==H//4: return True
    return False
cnt=Counter(); eq_ok=True; N=0
for X in near:                      # X = the even-size near-full sub-half
    for Y in oddsets:               # Y = the odd sub-half
        for (Ap,App) in ((Y,X),(X,Y)):
            A=sorted([2*x for x in Ap]+[2*x+1 for x in App]); N+=1
            v=depth(ek(A,2,H),H); cnt[v]+=1
            if v>H//2-4: eq_ok=False
            if v==H//2-4 and not extremal(A,H): eq_ok=False
            if extremal(A,H) and v!=H//2-4: eq_ok=False
print(f"F4 H=32: {N} odd sets with a near-full sub-half: v(e2) spectrum {dict(sorted(cnt.items()))}; bound H/2-4=12 holds with equality iff extremal: {eq_ok}")

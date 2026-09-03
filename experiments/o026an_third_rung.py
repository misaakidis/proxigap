"""O026an -- THE THIRD RUNG: no member at h = 64 has v(e1) = 8 with three odd pairs.

§43 found that at v = 8 the rung-16 and rung-32 laws alone leave 192 (R, section) configurations with |R| = 3 solvable as
multiplicity patterns.  Here the third rung is applied: a member at h = 64 with v(e1) = 8 and odd classes R u (R + 8) mod 16,
|R| = 3, would decompose (§42) as fibres at scale 32 over an even set Pbar plus a core C that is a section of the six odd
classes into Z/64 (one element in each class u mod 16, four choices each).  For every R c Z/8 with |R| = 3 up to translation
(21 sets) and every section (4^6 = 4096), §42's digit-lifting solver finds all Pbar with (fold) and (carry) satisfied and the
resulting sets are tested for phase and v(e1) = 8.  RESULT [M]: none -- 86,016 solver calls, 0 members.  With the census at 32
and the complete h = 64 census of §42 this is the antipodal law at v = 8, h = 64, as a three-rung consequence of the
fold-and-carry equations (scope: cores that are sections only; a core with an additional quarter-turn pair is not searched).
Run: python3 experiments/o026an_third_rung.py   (~8 min)"""
import sys, itertools, time; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o026al_antipodal_kernel.py')
src=open(HERE).read()
ns={'__file__': HERE}
exec(src[:src.index('# ================================================================ A. verification')], ns)
exec(src[src.index('def solve_pbar'):src.index('def enumerate_branch')], ns)
solve_pbar, ek, vw = ns['solve_pbar'], ns['ek'], ns['vw']
from o026_radial_escape import dstar
from collections import Counter
h=64; n=32; v=8; t0=time.time(); found={}; calls=0
for R in itertools.combinations(range(v),3):
    if R[0]!=0: continue
    A2=sorted(set(R)|{r+v for r in R})                      # 6 odd classes mod 16
    for sec in range(4**6):                                 # each class u mod 16 -> u + 16 k, k in 0..3, in Z/64
        C=[]; s=sec
        for u in A2: C.append(u+16*(s%4)); s//=4
        if any((t+n)%h in C for t in C): continue           # core must be pair-free at scale 32
        calls+=1
        for pbar in solve_pbar(C, n, unit=False):
            P=[t for t in range(n) if pbar>>t&1]
            if len(P)%2: continue
            S0=sorted(set(P)|{t+n for t in P}|set(C))
            if len(S0)!=2*len(P)+6 or len(S0)<6: continue
            S=tuple(S0)
            if ek(S,3,h)==0 and vw(ek(S,1,h),h)==v: found[S]=R
    print(f"R={R}: cumulative members with three odd pairs at v=8: {len(found)}; solver calls {calls}; {time.time()-t0:.0f}s", flush=True)
print("TOTAL members at h=64 with v(e1)=8 and |R|=3 (core = 6-element section, up to translation):", len(found))
for S in list(found)[:5]: print("   example:", S, "d* =", dstar(list(S),h)[0])
assert len(found) == 0
print("all assertions passed")

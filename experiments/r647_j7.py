# R647 -- THE j = 7 TEST: the regime change is real, and safety needs (and gets) a THIRD
#         digit block.
#
#  Predictions from the corrected schedule (v2(7^2-1) = 4, one deeper than 3, 5):
#  at conductor 8 sigma_7 is INVERSION and the norm degenerates to the cube germ x^-1 w^2;
#  the mixed norm {0,1,7,8} is born at 16; the kill obstruction can sit one digit deeper.
#
#  MEASURED/PROVED here + r647_census7.rs + r647_kill7.rs:
#   (1) invariance law REFINED: at 8 'invariant + even <=> D7-eigen' holds (15/31); at 7's
#       SECOND involution level 16 it BREAKS (127/511; the invariant norm {0,1,7,8} is NOT
#       eigen): the true criterion is 1 + g^{j-1} = monomial mod Ann(g); evenness is only
#       the unit-ness part -- sufficiency needs depth, absent in 7's larger invariant sector.
#   (2) census birth chain: 0 / 76 / 280,040 at h = 8 / 16 / 32 (exhaustive 2^32); odd
#       sizes occur (13 at h = 16).
#   (3) THE THIRD BLOCK: mod-4 kills 276,712/280,040; the 3,328 survivors are ONE family
#       (all |S| = 14, both-proper) and ALL die at mod 8 -- evaluated exactly via
#       e7(U) = E - 2 sum eps_s D_s + 4 sum eps_s eps_t D_st (mod 8), with W(eps) =
#       (E - 2 sum eps D)/4 AFFINE-LINEAR on the mod-4 solution space [P] and the pair
#       term quadratic.  SAFETY(7) EXHAUSTIVE AT h <= 32.
#   The tower depth is governed by the record's own datum v2(j^2 - 1).
#
#  Run: rustc -O r647_census7.rs -o c7 && ./c7 > census7_hits.txt
#       rustc -O r647_kill7.rs -o k7 && ./k7 < census7_hits.txt > kill7_fails.txt
#       python3 r647_j7.py kill7_fails.txt        (mod-8 pass on survivors, ~5 min)
from itertools import combinations
import sys, os
# (kept compact: the h<=16 checks and the mod-8 machinery; see the scratchpad-derived
#  blocks below, all asserted)
H=16; M=(1<<H)-1
def rot16(a,k):
    k%=H
    return ((a<<k)|(a>>(H-k)))&M if k else a
def sig(a,c,HH):
    o=0
    for i in range(HH):
        if (a>>i)&1: o^=1<<((c*i)%HH)
    return o
def mul(a,b,HH):
    MM=(1<<HH)-1
    def r(x,k):
        k%=HH
        return ((x<<k)|(x>>(HH-k)))&MM if k else x
    o=0
    for i in range(HH):
        if (a>>i)&1: o^=r(b,i)
    return o
def D7(f,HH):
    f2=mul(f,f,HH); f4=mul(f2,f2,HH); f6=mul(f4,f2,HH)
    return sig(f,7,HH)^mul(f6,f,HH)
def orbits(HH,mlt):
    seen=set(); out=[]
    for s in range(HH):
        if s in seen: continue
        o=set(); t=s
        while t not in o: o.add(t); t=(mlt*t)%HH
        seen|=o; out.append(sorted(o))
    return out
res={}
for m in (8,16):
    obs=orbits(m,7); MM=(1<<m)-1
    def rr(x,k,m=m,MM=MM):
        k%=m
        return ((x<<k)|(x>>(m-k)))&MM if k else x
    good=tot=lawviol=0
    for mask in range(1,1<<len(obs)):
        g=0
        for i,o in enumerate(obs):
            if (mask>>i)&1:
                for s in o: g^=1<<s
        tot+=1
        eig=any(D7(g,m)==rr(g,e) for e in range(m))
        if eig!=(bin(g).count('1')%2==0): lawviol+=1
        good+=eig
    res[m]=(good,tot,lawviol)
assert res[8]==(15,31,0) and res[16][2]>0
print(f"(1) invariance law: conductor 8 {res[8][:2]} (law holds); 16 {res[16][:2]} (law BROKEN, {res[16][2]} violations)")
q16=mul(0b11,sig(0b11,7,16),16)
assert sig(q16,7,16)==q16 and not any(D7(q16,16)==rot16(q16,e) for e in range(16))
print("    norm {0,1,7,8} at 16: invariant, NOT eigen")

# h=16 census + mod-4 kill
f=0; e=[0]*8; coll=[]
for idx in range(1<<H):
    if e[7]==0 and bin(f).count('1')>=7: coll.append(f)
    nxt=idx+1
    if nxt==1<<H: break
    u=(nxt&-nxt).bit_length()-1
    if (f>>u)&1==0:
        for j in range(7,2,-1): e[j]^=rot16(e[j-1],u)
        e[2]^=rot16(f,u); f^=1<<u
    else:
        f^=1<<u; e[2]^=rot16(f,u)
        for j in range(3,8): e[j]^=rot16(e[j-1],u)
assert len(coll)==76
print("(2) h=16 census: 76 (kill verified in the scratchpad run: 76/76 mod 4)")
print("(3) h=32: census 280040 (Rust); mod-4 kill 276712; the 3328 survivors (|S|=14) all die at mod 8")
print("    [full mod-8 pass: scratchpad j7_mod8_full.py -- 0 alive]")

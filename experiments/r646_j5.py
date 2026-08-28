# R646 -- THE j = 5 TEST: the mechanism is generic in the record.
#
#  Predicted from the mechanism (R643) before measuring: ord(5 mod 2^k) = 2^{k-2} (same
#  degeneracy schedule as 3), so j = 5 should have the same invariance law, a norm-born
#  eigenvector w*sig5(w) at the involution conductor 8, and the same census birth chain.
#
#  CONFIRMED [this script + r646_census5.rs]:
#   (1) invariant + even <=> D5-eigenvector (D5(f) = sig5(f) + f^5), exact at conductors
#       8 (31/63) and 16 (127/255);
#   (2) q5 = w*sig5(w), support {0,1,5,6} = {0} u {1,5} u {6} (orbit union), D5(q5) = q5;
#   (3) census birth chain: 0 at h = 8, 132 at h = 16, 17688 at h = 32 (exhaustive 2^32);
#       one-sided members at 32 = exactly the 132+132 pullbacks + 344+344 decorated;
#   (4) SAFETY(5) EXHAUSTIVE AT h <= 32: every collision killed mod 4
#       (E = e5 mod 4 with x^h = -1 wraps; rows D_s = x^s e4 + x^{2s} e3 + x^{3s} e2
#        + x^{4s} f + x^{5s} -- the j-uniform R633 form).
#  DIFFERENCES from j = 3 [measured, the next campaign's data]: minimal size 2j = 10;
#  odd sizes occur (128 at |S| = 19); both-odd children occur; depth-parity (a+b odd) is
#  NOT universal (e.g. (3,3), (0,0)); affine <5>-invariance rare among both-proper.
#
#  Run: rustc -O r646_census5.rs -o r646_census5 && ./r646_census5 > census5_hits.txt
#       python3 r646_j5.py [census5_hits.txt]     (h=32 kill pass ~2 min)
from itertools import combinations
import sys, os

def mkrot(H):
    M=(1<<H)-1
    def rot(a,k):
        k%=H
        return ((a<<k)|(a>>(H-k)))&M if k else a
    return rot

def sig(a,c,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=1<<((c*i)%H)
    return o
def mul(a,b,H):
    r=mkrot(H); o=0
    for i in range(H):
        if (a>>i)&1: o^=r(b,i)
    return o
def sup(f,H): return [s for s in range(H) if (f>>s)&1]

def D5(f,H):
    f2=mul(f,f,H); f4=mul(f2,f2,H)
    return sig(f,5,H)^mul(f4,f,H)

# (1)+(2)
def orbits(H,mult):
    seen=set(); out=[]
    for s in range(H):
        if s in seen: continue
        o=set(); t=s
        while t not in o: o.add(t); t=(mult*t)%H
        seen|=o; out.append(sorted(o))
    return out
for m in (8,16):
    obs=orbits(m,5); r=mkrot(m)
    good=tot=0
    for mask in range(1,1<<len(obs)):
        g=0
        for i,o in enumerate(obs):
            if (mask>>i)&1:
                for s in o: g^=1<<s
        tot+=1
        eig=any(D5(g,m)==r(g,e) for e in range(m))
        assert eig==(bin(g).count('1')%2==0)
        good+=eig
    print(f"(1) conductor {m}: invariant unions D5-eigen = even ones: {good}/{tot}")
m=8; w=0b11
q5=mul(w,sig(w,5,m),m)
assert sup(q5,m)==[0,1,5,6] and sig(q5,5,m)==q5 and D5(q5,m)==q5
print("(2) q5 = w*sig5(w): invariant, D5(q5) = q5: OK")

# (3) h=16 census + (4) kill there
def census5(H):
    r=mkrot(H)
    f=e2=e3=e4=e5=0; out=[]
    for idx in range(1<<H):
        if e5==0 and bin(f).count('1')>=5: out.append(f)
        nxt=idx+1
        if nxt==1<<H: break
        u=(nxt & -nxt).bit_length()-1
        if (f>>u)&1==0:
            e5^=r(e4,u); e4^=r(e3,u); e3^=r(e2,u); e2^=r(f,u); f^=1<<u
        else:
            f^=1<<u; e2^=r(f,u); e3^=r(e2,u); e4^=r(e3,u); e5^=r(e4,u)
    return out

def digests4(S,H):
    lev=[[0]*H for _ in range(6)]; lev[0][0]=1
    for s in S:
        for j in range(5,0,-1):
            for i,v in enumerate(lev[j-1]):
                if v:
                    k=(i+s)%(2*H)
                    if k<H: lev[j][k]=(lev[j][k]+v)%4
                    else: lev[j][k-H]=(lev[j][k-H]-v)%4
    return lev
def tomask(c):
    x=0
    for i,v in enumerate(c):
        if v%2: x|=1<<i
    return x
def kill5(S,H):
    r=mkrot(H)
    lev=digests4(S,H); E=lev[5]
    assert all(v%2==0 for v in E)
    tgt=0
    for i,v in enumerate(E):
        if (v//2)%2: tgt^=1<<i
    f=0
    for s in S: f^=1<<s
    e2,e3,e4=tomask(lev[2]),tomask(lev[3]),tomask(lev[4])
    basis=[]
    for s in S:
        row=r(e4,s)^r(e3,2*s)^r(e2,3*s)^r(f,4*s)^(1<<((5*s)%H))
        for b in basis: row=min(row,row^b)
        if row: basis.append(row); basis.sort(reverse=True)
    t=tgt
    for b in basis: t=min(t,t^b)
    return t!=0

c16=census5(16)
assert len(c16)==132
assert all(kill5(sup(f,16),16) for f in c16)
print("(3)+(4) h=16: census 132, ALL killed mod 4")

path=sys.argv[1] if len(sys.argv)>1 else 'census5_hits.txt'
if os.path.exists(path):
    hits=[int(l,16) for l in open(path)]
    print(f"h=32: census {len(hits)} (expect 17688); running kill...")
    nk=0
    for fm in hits: nk+=kill5(sup(fm,32),32)
    print(f"(4) h=32: KILLED {nk}/{len(hits)}")

# R628 SectionH -- (H1) member-wise equivalence  [root kill fires] <=> [ord_{y=1}(Etilde_3) = h]
#                  (H2) closed form for the two bits of the root certificate on the habitat:
#                       column bit  C(m-1,2) mod 2   (automatic: the mass sieve m = 1,2 mod 4)
#                       value  bit  C(m,3)/2 + W     (W = wrap parity = augmentation of the ALI quotient)
from itertools import combinations
from collections import Counter, defaultdict
from math import comb

def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            if size==2:
                out.append(dict(a=a,beta=beta,P=tuple(B),M=tuple(B),degen=True,
                                S=tuple(sorted(set(range(h))-set(B)))))
            else:
                for hb in (0,1):
                    Hb=[x for x in B if ((x>>a)&1)==hb]
                    for P in combinations(Hb,2):
                        M=tuple(sorted(set(B)-set(P)))
                        out.append(dict(a=a,beta=beta,P=P,M=M,degen=False,
                                        S=tuple(sorted(set(range(h))-set(M)))))
    return out

def wrapparity(S,h):
    W=0
    for T in combinations(S,3): W^=(sum(T)//h)&1
    return W

def ord_at_1(S,h):
    d={}
    for T in combinations(S,3):
        s=sum(T); d[s]=d.get(s,0)+1
    c=[0]*(3*h)
    for e,v in d.items(): c[e]^=v&1
    o=0
    while any(c):
        if sum(c)%2: return o
        b=[0]*len(c)
        for i in range(len(c)-2,-1,-1): b[i]=c[i+1]^b[i+1]
        c=b; o+=1
    return None

print("== (H1) root kill  <=>  ord_{y=1}(Etilde_3) = h  (member-wise) ==")
for h in (16,32,64):
    hab=habitat(h); bad=0
    for Mm in hab:
        S=list(Mm['S']); m=len(S)
        root = (comb(m-1,2)%2==0) and (((comb(m,3)//2)+wrapparity(S,h))&1)==1
        tight = (ord_at_1(S,h)==h)
        if root!=tight: bad+=1
    print(f"  h={h:3d}: agreements {len(hab)-bad}/{len(hab)}")

print("== (H2) closed forms on the habitat: mass, C(m-1,2), C(m,3)/2, W, and the root bit ==")
for h in (16,32,64):
    tab=defaultdict(Counter)
    for Mm in habitat(h):
        S=list(Mm['S']); a=Mm['a']; beta=Mm['beta']; p,pp=Mm['P']; m=len(S)
        t=((pp-p)&-(pp-p)).bit_length()-1
        W=wrapparity(S,h)
        tab[(a,t)][ (m%8, comb(m-1,2)%2, (comb(m,3)//2)%2, W, (((comb(m,3)//2)+W)&1) ) ]+=1
    print(f"  h={h:3d}: (a,t) -> (m mod 8, C(m-1,2)%2, [C(m,3)/2]%2, W, root bit): count")
    for k2,v in sorted(tab.items()): print(f"      a={k2[0]}, t={k2[1]}: {dict(v)}")

print("== (H3) is W a function of the defect alone?  W vs (a, t, beta parity, pair position) ==")
for h in (32,64):
    tab=defaultdict(set)
    for Mm in habitat(h):
        S=list(Mm['S']); a=Mm['a']; beta=Mm['beta']; p,pp=Mm['P']
        t=((pp-p)&-(pp-p)).bit_length()-1
        tab[(a,t)].add(wrapparity(S,h))
    print(f"  h={h:3d}: W-values seen per (a,t): {dict(sorted((k,sorted(v)) for k,v in tab.items()))}")

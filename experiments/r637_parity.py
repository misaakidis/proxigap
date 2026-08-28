# R637 -- layer 3 via the parity split.
#  (1) THE SPLIT [P]: with f = f_e + f_o and E := e2(S_e) + e2(S_o) (= the even part of e2),
#      the collision equation sigma_3 f = f(e2 + f^2) splits EXACTLY into
#          sigma_3 f_e = f_e (E + f_e^2)      and      sigma_3 f_o = f_o (E + f_o^2),
#      the cross terms cancelling identically.
#  (2) hence f_e != 0 => E + f_e^2 is a UNIT (sigma_3 preserves valuation), so |S_e| = |S_o| mod 2.
#  (3) THE PARITY DICHOTOMY [measured]: on every collision, one parity class is EMPTY or COMPLETE.
#  (4) THE DESCENT [P]: e2(full odd class) = 1_{r = 2 mod 4} = x^2 w^{h-4}; so if S_o is complete
#      then, with A := S_e/2 at conductor h/2,   e3(A) = |A_e| Z_odd + |A_o| Z_even.
#  (5) HONEST NEGATIVE: the shifted targets c_e Z_even + c_o Z_odd do NOT inherit the dichotomy.
from itertools import combinations
from collections import Counter

def mulR(a,b,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v: o[(i+j)%h]^=1
    return o
def sigR(a,c,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u: o[(c*i)%h]^=1
    return o
def valw(a,h):
    c=a[:]
    for i in range(h):
        if sum(c)%2: return i
        b=[0]*h
        for j in range(h-2,-1,-1): b[j]=c[j+1]^b[j+1]
        c=b
    return h
def ej(S,j,h):
    e=[0]*h
    if j==0: e[0]=1; return e
    for T in combinations(S,j): e[sum(T)%h]^=1
    return e
def Zsub(h,r,mod):
    z=[0]*h
    for s in range(h):
        if s%mod==r: z[s]^=1
    return z
def ind(S,h):
    f=[0]*h
    for s in S: f[s]^=1
    return f
def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        if size<2: continue
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            if size==2: out.append(tuple(sorted(set(range(h))-set(B))))
            else:
                for hb in (0,1):
                    H=[x for x in B if ((x>>a)&1)==hb]
                    for P in combinations(H,2):
                        out.append(tuple(sorted(set(range(h))-(set(B)-set(P)))))
    return out

print("== (1)/(2)/(3)/(4) on the full collision census (h = 8, 16) and the h = 32 habitat ==")
for h in (8,16,32):
    if h<=16:
        coll=[S for m in range(3,h+1) for S in combinations(range(h),m) if not any(ej(S,3,h))]
    else:
        coll=[S for S in habitat(h) if not any(ej(list(S),3,h))]
    split=prod0=dich=desc=e2ok=0; nd=0
    for S in coll:
        S=list(S); Se=[s for s in S if s%2==0]; So=[s for s in S if s%2]
        fe,fo=ind(Se,h),ind(So,h)
        E=[u^v for u,v in zip(ej(Se,2,h), ej(So,2,h))]
        split += (sigR(fe,3,h)==mulR(fe,[u^v for u,v in zip(E,mulR(fe,fe,h))],h)
                  and sigR(fo,3,h)==mulR(fo,[u^v for u,v in zip(E,mulR(fo,fo,h))],h))
        prod0 += (not any(mulR(fe,fo,h)))
        dich  += (not Se) or (not So) or len(Se)==h//2 or len(So)==h//2
        if len(So)==h//2 and len(Se)<h//2:
            e2ok += (ej(So,2,h)==Zsub(h,2,4))
            A=[s//2 for s in Se]; hp=h//2
            Ae=sum(1 for a_ in A if a_%2==0); Ao=len(A)-Ae
            rhs=[0]*hp
            if Ae%2: rhs=[u^v for u,v in zip(rhs,Zsub(hp,1,2))]
            if Ao%2: rhs=[u^v for u,v in zip(rhs,Zsub(hp,0,2))]
            nd+=1; desc += (ej(A,3,hp)==rhs)
    n=len(coll)
    print(f"  h={h:3d}: collisions {n};  parity split {split}/{n};  f_e f_o = 0 {prod0}/{n};"
          f"  DICHOTOMY {dich}/{n};  e2(full class) {e2ok}/{nd};  descent {desc}/{nd}")

print("== (5) the shifted targets do NOT inherit the dichotomy ==")
for h in (8,16):
    for ce in (0,1):
        for co in (0,1):
            tgt=[0]*h
            if ce: tgt=[u^v for u,v in zip(tgt,Zsub(h,0,2))]
            if co: tgt=[u^v for u,v in zip(tgt,Zsub(h,1,2))]
            sols=[S for m in range(3,h+1) for S in combinations(range(h),m) if ej(S,3,h)==tgt]
            bad=sum(1 for S in sols
                    if not((not [s for s in S if s%2==0]) or (not [s for s in S if s%2])
                           or len([s for s in S if s%2==0])==h//2 or len([s for s in S if s%2])==h//2))
            print(f"  h={h:3d} target (c_e,c_o)=({ce},{co}): solutions {len(sols):3d};"
                  f"  violating the dichotomy: {bad}")

# R651 -- THE RIGIDITY ARCHIPELAGO: the (G', tau) table at order 32.
#
#  Model R(G',tau) = Z[G']/(x_tau + 1); pair-free supports; census mod 2 in F2[G'/tau];
#  mod-4 kill; exact-zero search over every survivor's complete word space.
#
#  RESULT (deep-antipode column):
#    Z32, tau=16          1 x Z[zeta32]   RIGID   (0 exact zeros; reproduces B166)
#    Z16xZ2, tau=(8,0)    2 x Z[zeta16]   FAILS   (8 exact zeros)
#    Z8xZ4,  tau=(4,0)    4 x Z[zeta8]    FAILS   (16)
#    Z8xZ4,  tau=(0,2)    mixed           FAILS   (16)
#    Z8xZ2^2, tau deep    4 x Z[zeta8]    FAILS   (64)
#    Z4^2xZ2, tau deep    Z[i]-mixed      FAILS   (32)
#    Z4xZ2^3, tau=(2,0..) 8 x Z[i]        RIGID   (0 exact zeros over all 840 survivors'
#                                                  full word spaces -- the GAUSSIAN corner,
#                                                  the Z4-linear/Kerdock world)
#  All split-antipode models fail (R650).  The rigid locus at order 32 is TWO ISLANDS --
#  the extremes of the dominance chain among Z/4-containing partitions -- separated by a
#  failing middle: rigidity is NOT convex in the (partition, antipode-depth) plane.
#
# Model: R(G',tau) = Z[G']/(x_tau + 1); pair-free supports = transversal choices.
# Census mod 2 in F2[Q], Q = G'/<tau>; mod-4 kill; exact zeros on survivors.
from itertools import combinations, product

def model(shape, tau):
    els=list(product(*[range(m) for m in shape]))
    idx={e:i for i,e in enumerate(els)}
    N=len(els)
    add=[[idx[tuple((a+b)%m for a,b,m in zip(x,y,shape))] for y in els] for x in els]
    ti=idx[tau]
    # transversal of {g, g+tau}: rep = min index
    rep=[0]*N; sgn=[1]*N   # g = sgn * rep in R (x_tau = -1)
    cls={}
    for i in range(N):
        j=add[i][ti]
        r=min(i,j)
        rep[i]=r; sgn[i]=1 if i==r else -1
    trans=sorted(set(rep))
    tpos={t:k for k,t in enumerate(trans)}   # 16 slots
    # quotient group Q on the transversal-slots: q-add
    qadd=[[tpos[rep[add[trans[a]][trans[b]]]] for b in range(16)] for a in range(16)]
    return N,add,ti,rep,sgn,trans,tpos,qadd

def census_and_kill(shape,tau,name):
    N,add,ti,rep,sgn,trans,tpos,qadd=model(shape,tau)
    Q=16
    # mod-2 census over subsets of Q via Gray walk: e2,e3 masks over Q-slots
    def qshift(mask,a):
        o=0
        for i in range(Q):
            if (mask>>i)&1: o|=1<<qadd[a][i]
        return o
    f=e2=e3=0; coll=[]
    for i in range(1<<Q):
        if e3==0 and bin(f).count('1')>=3: coll.append(f)
        nxt=i+1
        if nxt==1<<Q: break
        u=(nxt&-nxt).bit_length()-1
        if (f>>u)&1==0:
            e3^=qshift(e2,u); e2^=qshift(f,u); f^=1<<u
        else:
            f^=1<<u; e2^=qshift(f,u); e3^=qshift(e2,u)
    # per collision: mod-4 kill in R (basis = 16 transversal slots, signs via tau)
    def mul3(a,b,c):
        # product of three group elements -> (slot, sign)
        g=add[add[a][b]][c]
        return tpos[rep[g]], sgn[g]
    nk=0; surv=[]
    for fm in coll:
        S=[trans[i] for i in range(Q) if (fm>>i)&1]   # choose transversal reps (word = flips)
        n=len(S)
        # E mod 4 (all-plus reps)
        E=[0]*Q
        for T in combinations(S,3):
            sl,sg=mul3(*T)
            E[sl]=(E[sl]+sg)%4
        if any(v%2 for v in E): print("  ODD E?!",name,S); continue
        tgt=0
        for r_,v in enumerate(E):
            if (v//2)%2: tgt^=1<<r_
        # rows D_s = pi(s)*e2(pi(S\s)) mod 2 over F2[Q]
        basis=[]
        for s in S:
            e2m=0
            for a,b in combinations([x for x in S if x!=s],2):
                g=add[a][b]; e2m^=1<<tpos[rep[g]]
            row=qshift(e2m,tpos[rep[s]])
            for bb in basis: row=min(row,row^bb)
            if row: basis.append(row); basis.sort(reverse=True)
        t=tgt
        for bb in basis: t=min(t,t^bb)
        if t: nk+=1
        else: surv.append(S)
    # exact zeros on survivors
    nzero=0; ex=None
    for S in surv:
        n=len(S)
        if n>16: continue
        for eps in range(1<<(n-1)):
            c=[0]*Q; bad=False
            for T in combinations(range(n),3):
                sl,sg=mul3(S[T[0]],S[T[1]],S[T[2]])
                s2=sg
                for t_ in T:
                    if (eps>>t_)&1: s2=-s2
                c[sl]+=s2
            if all(v==0 for v in c):
                nzero+=1
                if ex is None: ex=(S,eps)
                break
    print(f"{name:28s}: collisions {len(coll):5d}; mod4-killed {nk}; survivors {len(surv)}; EXACT ZEROS {nzero}"+(f"  e.g. {ex}" if ex else ""))

census_and_kill((32,),(16,),          "Z32, tau=16  [prize]")
census_and_kill((16,2),(8,0),         "Z16xZ2, tau=(8,0) deep")
census_and_kill((8,4),(4,0),         "Z8xZ4, tau=(4,0) deepest")
census_and_kill((8,4),(0,2),         "Z8xZ4, tau=(0,2)")
census_and_kill((8,2,2),(4,0,0),     "Z8xZ2^2, tau=(4,0,0)")
census_and_kill((4,4,2),(2,0,0),     "Z4^2xZ2, tau=(2,0,0)")
census_and_kill((4,2,2,2),(2,0,0,0), "Z4xZ2^3, tau=(2,0,0,0)")

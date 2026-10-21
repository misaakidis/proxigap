# complete census of the zeros of e_7 on 14-subsets of mu_32, by number of singles s, via the configuration lift:
# T = R ⊔ ±sqrt(Q), condition sum_{l<=3} (-1)^l e_l(Q) b_{3-l}(R) = 0, b_i = e_{2i+1}(R); modulo two primes p = 1 mod 32
import itertools, numpy as np, time, sys, pickle
N=32; h=16
P=[998244353, 7340033]
def root(o,p):
    for x in range(2,p):
        g=pow(x,(p-1)//o,p)
        if pow(g,o//2,p)==p-1: return g
Z=[root(N,p) for p in P]
pw=[[pow(Z[i],e,P[i]) for e in range(N)] for i in range(2)]
def esym_Q(Qs,i):          # rows: subsets Q of Z/16 (points zeta_32^{2s}); returns (len, 4) e_0..e_3 mod p
    p=P[i]; out=np.zeros((len(Qs),4),dtype=np.int64)
    for r,Q in enumerate(Qs):
        e=[1,0,0,0]
        for s_ in Q:
            v=pw[i][(2*s_)%N]
            for k in range(3,0,-1): e[k]=(e[k]+e[k-1]*v)%p
        out[r]=e
    return out
def bvec(C,i):             # all sign vectors for class set C: (2^s, 4) of (b0..b3) = (e1,e3,e5,e7) mod p
    p=P[i]; s=len(C); signs=np.array(list(itertools.product((0,1),repeat=s)),dtype=np.int64)
    E=np.zeros((len(signs),s+1),dtype=np.int64); E[:,0]=1
    for col,a in enumerate(C):
        v=np.where(signs[:,col]==0, pw[i][a%N], pw[i][(a+h)%N]).astype(np.int64)
        for k in range(s,0,-1): E[:,k]=(E[:,k]+E[:,k-1]*v)%p
    B=np.zeros((len(signs),4),dtype=np.int64)
    for k in range(4):
        if 2*k+1<=s: B[:,k]=E[:,2*k+1]
    return signs,B
total={}; masks=[]
t0=time.time()
for s in range(0,15,2):
    q=(14-s)//2; cnt=0
    for C in itertools.combinations(range(h),s):
        rest=[a for a in range(h) if a not in C]
        Qs=list(itertools.combinations(rest,q))
        hits=None
        for i in range(2):
            Eq=esym_Q(Qs,i); signs,B=bvec(C,i); p=P[i]
            sgn=np.array([1,-1,1,-1],dtype=np.int64)
            # condition: sum_l (-1)^l e_l(Q) b_{3-l}(R)
            M=(Eq*sgn) % p                                   # (nQ,4) with columns l=0..3
            Brev=B[:,::-1]                                   # b_{3-l}
            D=(M[:,None,:]*Brev[None,:,:]).sum(axis=2)%p     # (nQ, 2^s)
            z=(D==0)
            hits=z if hits is None else (hits & z)
        qi,si=np.nonzero(hits); cnt+=len(qi)
        for a_,b_ in zip(qi,si):
            sg=signs[b_]; R=[c+h*int(x) for c,x in zip(C,sg)]; Q=Qs[a_]
            m=0
            for x in R: m|=1<<x
            for x in Q: m|=(1<<x)|(1<<(x+h))
            masks.append(m)
    total[s]=cnt
    print("s=%2d singles: %d zeros (%.0f s)"%(s,cnt,time.time()-t0),flush=True)
print("total zeros of e_7 on 14-subsets of mu_32:",sum(total.values()))
pickle.dump((total,masks),open("full32.pkl","wb"))

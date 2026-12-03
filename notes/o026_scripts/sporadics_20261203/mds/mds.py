# Higher-order MDS horizon test for RS over mu_n in characteristic 0 (complex roots of unity, numerical rank).
# Columns h(x) = (x^1..x^W).  For supports E_1..E_l (|E_i| = t_i <= W): d = dim of the intersection of the V_{E_i};
# generic g = max over set partitions of sum_j |cap_{P_j} E| - (s-1) W  (BGM).  Report defects d > g and symmetry.
import numpy as np, itertools, sys
from collections import Counter, defaultdict
n=int(sys.argv[1]); W=int(sys.argv[2]); ell=int(sys.argv[3]); sizes=[int(v) for v in sys.argv[4].split(',')]
mode=sys.argv[5] if len(sys.argv)>5 else "exhaustive"
Z=np.exp(2j*np.pi*np.arange(n)/n); Hc=np.stack([Z**j for j in range(1,W+1)])  # W x n
def partitions(s):
    if not s: yield []; return
    f=s[0]
    for p in partitions(s[1:]):
        for i in range(len(p)): yield p[:i]+[[f]+p[i]]+p[i+1:]
        yield [[f]]+p
PARTS=list(partitions(list(range(ell))))
def generic(Es):
    best=0
    for P in PARTS:
        v=sum(len(frozenset.intersection(*[Es[i] for i in blk])) for blk in P)-(len(P)-1)*W
        best=max(best,v)
    return best
def bigmat(Es):
    blocks=[Hc[:,sorted(E)] for E in Es]; t=[b.shape[1] for b in blocks]; T=sum(t)
    M=np.zeros(((ell-1)*W,T),complex)
    for r in range(1,ell):
        M[(r-1)*W:r*W,0:t[0]]=blocks[0]
        off=sum(t[:r]); M[(r-1)*W:r*W,off:off+t[r]]=-blocks[r]
    return M
def symm(Es):
    S=set(frozenset(E) for E in Es); rot=[];ref=[]
    for b in range(1,n):
        if set(frozenset((x+b)%n for x in E) for E in S)==S: rot.append(b)
    for c in range(n):
        if set(frozenset((c-x)%n for x in E) for E in S)==S: ref.append(c)
    coset=min([M for M in (2,4,8) if n%M==0 and all(all(((x+n//M)%n) in E for x in E) for E in S)] or [0])
    core=frozenset.intersection(*S); rest=[sorted(E-core) for E in S]
    inv='-'
    if all(len(r)==2 for r in rest):
        sums={(a+b)%n for a,b in rest}; diffs={(b-a)%n for a,b in rest}
        if len(sums)==1: inv='reflection'
        elif all(((b-a)%n)==n//2 for a,b in rest): inv='half-turn'
        else: inv='sporadic-involution'
    return len(rot),len(ref),coset,len(core),inv
subsets={t:[frozenset(c) for c in itertools.combinations(range(n),t)] for t in set(sizes)}
# representatives of E_1 under rotation and x -> -x (exponent negation = inversion) and power maps (Galois)
G=[(b,u) for b in range(n) for u in range(1,n,2)]
def canon(E): return min(tuple(sorted((u*x+b)%n for x in E)) for b,u in G)
reps=sorted({canon(E) for E in subsets[sizes[0]]})
defects=Counter(); examples=defaultdict(list); tested=0
rng=np.random.default_rng(1)
for r in reps:
    E1=frozenset(r)
    others=[subsets[t] for t in sizes[1:]]
    combos=itertools.product(*others) if mode=="exhaustive" else (tuple(o[rng.integers(len(o))] for o in others) for _ in range(int(mode)))
    batch=[];meta=[]
    def flush():
        global tested
        if not batch: return
        Ms=np.stack(batch); sv=np.linalg.svd(Ms,compute_uv=False)
        ranks=(sv>1e-8*sv[:,:1]).sum(1)
        for (Es,g),rk in zip(meta,ranks):
            d=sum(len(E) for E in Es)-int(rk)
            if d>g:
                key=(d-g,)+symm(Es); defects[key]+=1
                if len(examples[key])<2: examples[key].append([sorted(E) for E in Es])
        tested+=len(batch); batch.clear(); meta.clear()
    for rest in combos:
        Es=[E1]+list(rest)
        if any(Es[i]==Es[j] for i,j in itertools.combinations(range(ell),2)): continue
        batch.append(bigmat(Es)); meta.append((Es,generic(Es)))
        if len(batch)>=20000: flush()
    flush()
print(f"n={n} W={W} l={ell} sizes={sizes}: reps {len(reps)}, tested {tested}, defect classes (excess, #rotations, #reflections, coset M):")
for k,v in sorted(defects.items(),key=lambda t:-t[1])[:15]: print("  ",v,k,examples[k][0])
print("  total defects:",sum(defects.values()))

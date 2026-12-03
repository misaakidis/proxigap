# Concurrency of three chords {a_i,b_i} of the regular L-gon: sum_cyc cos(phi_i) sin(alpha_k - alpha_j) = 0, i.e. six
# sines sin(pi m_r / L) with m = (a_k+b_k-a_j-b_j) +- (b_i-a_i).  Check: (i) numerically zero for every sporadic class;
# (ii) the six m's split into zeros (m = 0 or L mod 2L) and cancelling pairs (m' = -m or m' = m + L mod 2L);
# (iii) count pairing patterns (which sine pairs with which, and how), up to the S3 x (Z/2)^3 symmetry.
import pickle, itertools, math
data=pickle.load(open('invclasses.pkl','rb'))
CYC=[(0,1,2),(1,2,0),(2,0,1)]
def ms(ch,L):
    out=[]
    for i,j,k in CYC:
        (ai,bi),(aj,bj),(ak,bk)=ch[i],ch[j],ch[k]
        for sg in (1,-1): out.append((ak+bk-aj-bj+sg*(bi-ai)))
    return out
def decomp(m,L):
    M=2*L
    def rec(idx):
        if not idx: return [[]]
        a=idx[0]; res=[]
        if m[a]%L==0:
            res+= [[('zero',a)]+r for r in rec(idx[1:])]
        for t in idx[1:]:
            rest=[x for x in idx[1:] if x!=t]
            if (m[a]+m[t])%M==0: res+=[[('neg',a,t)]+r for r in rec(rest)]
            if (m[t]-m[a]-L)%M==0: res+=[[('anti',a,t)]+r for r in rec(rest)]
        return res
    return rec(list(range(6)))
pat_all={}
for L in sorted(data):
    bad=0; pats=set()
    for cls in data[L]:
        ch=[tuple(p) for p in cls]
        m=ms(ch,L)
        val=sum(math.sin(math.pi*x/L) for x in m)
        assert abs(val)<1e-9, (L,cls,val)
        D=decomp(m,L)
        if not D: bad+=1
        for d in D: pats.add(tuple(sorted((x[0],)+tuple(x[1:]) for x in d)))
    pat_all[L]=pats
    print(f"L={L}: classes {len(data[L])}, concurrency identity holds for all, without a zero/pair decomposition {bad}, raw pairing patterns {len(pats)}")
print("patterns new after L=16:", [len(pat_all[L]-pat_all[16]) for L in (32,64)])

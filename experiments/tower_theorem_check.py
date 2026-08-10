import itertools, collections
u=16; a=6; half=u//2   # Z[zeta_16] = Z[x]/(x^8+1)
def addvec(exps):
    v=[0]*half
    for e in exps:
        e%=u
        if e<half: v[e]+=1
        else:      v[e-half]-=1
    return tuple(v)
subs=list(itertools.combinations(range(u),a))
print("subsets",len(subs))
# char-0 grouping
bysum=collections.defaultdict(list); byps=collections.defaultdict(list)
for A in subs:
    s=addvec(A); P=sum(A)%u
    bysum[s].append(A); byps[(P,s)].append(A)
m1=max(len(v) for v in bysum.values()); m2=max(len(v) for v in byps.values())
print("char0 max SUM fibre:",m1,"  predicted C(8,3)=",56)
print("char0 max (PROD,SUM) fibre:",m2,"  predicted C(8,3)/8=",7)
# antipodal-swap check on the largest sum fibre
big=max(bysum.values(),key=len); A0=set(big[0]); ok=True
for A in big:
    d1=A0-set(A); d2=set(A)-A0
    for D in (d1,d2):
        if any(((e+half)%u) not in D for e in D): ok=False
print("symmetric differences are unions of antipodal pairs:",ok)
# how many antipodal pairs in the argmax support
def npairs(A): return sum(1 for e in A if e<half and (e+half) in A)
print("antipodal pairs in argmax of (P,S):",npairs(max(byps.values(),key=len)[0]),"(max possible",a//2,")")
# mod-p behaviour of the two families
def sigma(A,j):  # elementary symmetric in Z[zeta]:返回 vector
    acc={():1}
    tot=[0]*half
    for S in itertools.combinations(A,j):
        v=addvec([sum(S)])  # product of the j roots = zeta^(sum)
        for i in range(half): tot[i]+=v[i]
    return tot
sig={}
for A in subs: sig[A]=[sigma(A,j) for j in range(a+1)]
for p in [17,97,257,769,2081,65537]:
    if (p-1)%u: print("skip",p); continue
    # find primitive u-th root w mod p
    w=None
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if all(pow(c,d,p)!=1 for d in [1,2,4,8]) and pow(c,u,p)==1: w=c; break
    def red(v): return sum(vi*pow(w,i,p) for i,vi in enumerate(v))%p
    f=collections.Counter((sum(A)%u, red(addvec(A))) for A in subs)
    best_ps=max(f.values())
    bestmono=0
    for j in range(a):
        cnt=sum(1 for A in subs if red(sig[A][j])==0 and red(sig[A][j+1])==0)
        bestmono=max(bestmono,cnt)
    print(f"p={p:6d}  (PROD,SUM)-pin max={best_ps:5d}   two-consecutive-sigma max={bestmono:5d}   C(u,a)/(u*p)={len(subs)/(u*p):8.2f}")

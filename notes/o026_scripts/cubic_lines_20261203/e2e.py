# n'=16, m=5: pencils Pi with L = Pi^perp spanned by locators of chosen 6-sets (adversarial: three sets through one
# 3-base along a K=3 cubic line). Count all U (|U|=6) with sigma_U in L; check per-(m-2)-base counts <= 3, the
# identity sum_P #U>P = |S_L| C(m+1,3), and non-degeneracy (no functional of Pi supported on <= m-1 points).
import itertools, random
p=(1<<61)-1  # not 1 mod 16; use p = 2^64 - 59? pick a prime = 1 mod 16:
def isp(q):
    if q<2: return False
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if q%a==0: return q==a
    d=q-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x=pow(a,d,q)
        if x in(1,q-1): continue
        for _ in range(s-1):
            x=x*x%q
            if x==q-1: break
        else: return False
    return True
p=(1<<61)+1
while not isp(p): p+=16
n=16; m=5
g=next(g for g in range(2,99) if pow(pow(g,(p-1)//n,p),n//2,p)!=1); z=pow(g,(p-1)//n,p); Z=[pow(z,i,p) for i in range(n)]
def loc(S):
    c=[1]
    for s in S:
        x=Z[s]; c=[(a-x*b)%p for a,b in zip(c+[0],[0]+c)]
    return c  # coefficients low..high? c[0]=leading after this recursion; consistent use only
def rank(M):
    M=[r[:] for r in M]; rk=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=next((i for i in range(rk,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; iv=pow(M[rk][c],p-2,p)
        M[rk]=[v*iv%p for v in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
lines=[[(0,1,8),(2,9,10),(3,5,7)],[(0,2,4),(5,13,14),(6,7,15)]]
for trial in range(6):
    T=lines[trial%2]; used=set(sum(T,()))
    Pb=random.sample([i for i in range(n) if i not in used],3)
    gens=[sorted(Pb+list(t)) for t in T]
    G=[loc(U) for U in gens]
    while rank(G)<m: G.append(loc(sorted(random.sample(range(n),m+1))))
    S=[U for U in itertools.combinations(range(n),m+1) if rank(G+[loc(U)])==m]
    per={}
    for U in S:
        for Pp in itertools.combinations(U,m-2): per[Pp]=per.get(Pp,0)+1
    # non-degeneracy: Pi = L^perp; functional supported on Q (|Q|=m-1) in Pi <=> exists combo of ev_Q killing L
    # <=> rank([ev_x(L-basis) for x in Q]) < |Q|
    def ev(x,c): return sum(ci*pow(Z[x],len(c)-1-i,p) for i,ci in enumerate(c))%p
    degen=any(rank([[ev(x,c) for c in G] for x in Q])<m-1 for Q in itertools.combinations(range(n),m-1))
    print(f"trial {trial}: |S_L|={len(S)} maxPerBase={max(per.values())} identity {sum(per.values())}=={len(S)*10} degenerate={degen}")

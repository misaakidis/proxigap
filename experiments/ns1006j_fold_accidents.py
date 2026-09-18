import sys, itertools, collections
sys.path.insert(0,'experiments')
from ns1006c_orthocentre import concurrent_exact
n=32
def root(p):
    g=next(x for x in range(2,p) if pow(x,(p-1)//2,p)!=1)
    return pow(g,(p-1)//n,p)
def terms(ch):
    (a,b),(c,d),(e,f)=ch
    return [(1,c+e+f),(1,d+e+f),(-1,c+d+e),(-1,c+d+f),(-1,a+e+f),(-1,b+e+f),(1,a+c+d),(1,b+c+d),(1,a+b+e),(1,a+b+f),(-1,a+b+c),(-1,a+b+d)]
def ev(T,X,p): return sum(s*X[e%n] for s,e in T)%p
chords=[(a,b) for a in range(n) for b in range(a+1,n)]
for p in (3041,17729,30113,32257,156353):
    w=root(p); X=[pow(w,i,p) for i in range(n)]; Xm=[pow(p-w,i,p) for i in range(n)]
    # concurrent triples via points
    pts=collections.defaultdict(set)
    S=[((X[a]+X[b])%p, X[a]*X[b]%p) for a,b in chords]
    for i,j in itertools.combinations(range(len(chords)),2):
        (s1,c1),(s2,c2)=S[i],S[j]
        if c1==c2 or len(set(chords[i]+chords[j]))<4: continue
        wp=(s1-s2)*pow(c1-c2,p-2,p)%p; ww=(s1-wp*c1)%p
        if ww==0 and wp==0: continue
        pts[(ww,wp)].add(i); pts[(ww,wp)].add(j)
    single=double=0; evenodd=collections.Counter()
    for s in pts.values():
        for tr in itertools.combinations(sorted(s),3):
            ch=[chords[i] for i in tr]
            if concurrent_exact(n,ch): continue
            T=terms(ch)
            if ev(T,Xm,p)==0: double+=1
            else: single+=1
            ne=sum(1 for sg,e in T if e%2==0); evenodd[ne]+=1
    print(p,"accidental triples: single-prime",single,"both antipodal primes",double,"| #even-exponent terms among 12:",dict(evenodd))

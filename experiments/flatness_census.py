import itertools, cmath, math, random
import numpy as np
gam=0.5772156649015329

def report(u):
    m=u//2
    Z=np.array([cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)])
    P=np.array([[z**j for j in range(m)] for z in Z])      # m x m
    def norms(V):                                          # V: (n,m) int array
        vals=V@P.T                                         # (n,m) complex
        return np.rint(np.prod(vals,axis=1).real)
    print(f"=== u={u}, m={m} ===")
    print(f"AM-GM ceiling N(v) <= w^(m/2);  gamma(w) := max N^(2/m)/w  (=1 iff perfect negacyclic autocorrelation)")
    print(f"{'w':>4} {'#sampled':>10} {'maxN^(2/m)':>12} {'gamma_max':>10} {'medN^(2/m)':>12} {'gamma_med':>10}  (e^-gamma={math.exp(-gam):.4f})")
    rows={}
    for w in range(1,m+1):
        if math.comb(m,w)*2**w <= 300000:
            V=[]
            for S in itertools.combinations(range(m),w):
                for sg in itertools.product((1,-1),repeat=w):
                    a=[0]*m
                    for i,j in enumerate(S): a[j]=sg[i]
                    V.append(a)
            V=np.array(V,dtype=np.int64); exhaustive=True
        else:
            V=np.zeros((200000,m),dtype=np.int64)
            for r in range(200000):
                for j in random.sample(range(m),w): V[r,j]=random.choice((1,-1))
            exhaustive=False
        N=norms(V)
        N=N[N>0]
        g=N**(2.0/m)
        mx=g.max(); md=float(np.median(g))
        rows[w]=(mx/w, md/w)
        print(f"{w:>4} {len(N):>10} {mx:>12.4f} {mx/w:>10.4f} {md:>12.4f} {md/w:>10.4f}  {'(exh)' if exhaustive else '(rnd)'}")
    return rows

random.seed(1)
r8=report(16)
print()
r16=report(32)

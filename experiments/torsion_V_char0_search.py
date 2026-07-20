import numpy as np, sympy
from sympy import cyclotomic_poly, Poly, symbols
from itertools import combinations_with_replacement as cwr
x=symbols('x')

def reduced_vectors(N):
    phi=Poly(cyclotomic_poly(N,x),x); d=phi.degree()
    asc=[int(c) for c in phi.all_coeffs()][::-1]
    tail=np.array([-asc[i] for i in range(d)],dtype=object)
    red=np.zeros((N,d),dtype=object); red[0,0]=1
    v=np.zeros(d,dtype=object); v[0]=1
    for k in range(1,N):
        new=np.zeros(d,dtype=object); new[1:]=v[:d-1]; lead=v[d-1]
        if lead!=0: new=new+lead*tail
        v=new; red[k]=v
    return red.astype(np.int64), d

def analyze(N):
    red,d=reduced_vectors(N)
    red2=red[[(2*k)%N for k in range(N)]]
    zero=np.zeros(d,dtype=np.int64).tobytes()
    buckets={}
    for t in cwr(range(N),3):
        e1=(red[t[0]]+red[t[1]]+red[t[2]]); e2=(red2[t[0]]+red2[t[1]]+red2[t[2]])
        buckets.setdefault((e1.tobytes(),e2.tobytes()),[]).append(t)
    zero_pairs=0; other_pairs=0; other_examples=[]
    for (k1,k2),v in buckets.items():
        if len(v)<2: continue
        pr=len(v)*(len(v)-1)
        if k1==zero and k2==zero:
            zero_pairs+=pr
        else:
            other_pairs+=pr
            if len(other_examples)<3: other_examples.append((v[0],v[1]))
    return zero_pairs, other_pairs, other_examples

print("N : e1=e2=0 pairs (zeta3-coset, pos-dim) | OTHER pairs (candidate isolated/other) : examples")
for N in list(range(1,71)):
    zp,op,ex=analyze(N)
    if zp>0 or op>0:
        flag=' <-- 2POWER' if (N&(N-1))==0 else ''
        print(f"{N:>4}: zero={zp:>5}  other={op:>5}  {ex if op>0 else ''}{flag}")

"""[T] Section 255: binary rank polarization and its exact connecting map.
The four fixed configurations have (full,sum,intersection,carry) ranks
(39,20,12,7) at p=97 and (40,20,12,8) at p=193,257,65537.
The carry matrix has 13 rows and 8 columns. Additional deterministic random
checks test the identity and the antipodally invariant equality case.
Requires numpy; runtime under three seconds. The prize is not proved.
"""
"""Test rank polarization for arbitrary agreement constraints, retaining both children."""
from random import Random
import numpy as np

def basis(rows,n,p):
    if not rows:return []
    A=np.array(rows,dtype=np.int64)%p;h=0
    for j in range(n):
        nz=np.flatnonzero(A[h:,j])
        if not len(nz):continue
        i=h+int(nz[0]);A[[h,i]]=A[[i,h]]
        A[h]=A[h]*pow(int(A[h,j]),-1,p)%p
        factors=A[:,j].copy();factors[h]=0
        A=(A-factors[:,None]*A[h])%p
        h+=1
        if h==len(A):break
    return A[:h].tolist()

def nullspace(rows,n,p):
    B=basis(rows,n,p);piv=[next(i for i,v in enumerate(r) if v) for r in B]
    out=[]
    for j in range(n):
        if j in piv:continue
        v=[0]*n;v[j]=1
        for h,i in enumerate(piv):v[i]=-B[h][j]%p
        out.append(v)
    return out

def intersection(U,V,h,p):
    return nullspace(basis(nullspace(U,h,p)+nullspace(V,h,p),h,p),h,p)

def constraints(S,z,p):
    # Sum lambda_i = sum z_i lambda_i = 0, supported in S.
    m=len(z);S=sorted(S)
    if len(S)<3:return []
    i,j=S[:2];out=[]
    for l in S[2:]:
        v=[0]*m;v[i]=(z[j]-z[l])%p;v[j]=(z[l]-z[i])%p;v[l]=(z[i]-z[j])%p
        out.append(v)
    return basis(out,m,p)

def matrix(spaces,xs,k,m,p):
    rows=[]
    for U,x in zip(spaces,xs):
        for u in U:rows.append([u[i]*pow(x,j,p)%p for j in range(k) for i in range(m)])
    return rows

def fullrank(spaces,xs,k,m,p):return len(basis(matrix(spaces,xs,k,m,p),k*m,p))

def split(spaces,xs,m,p):
    n=len(xs);assert n%2==0
    ys=[];sums=[];ints=[]
    for i in range(n//2):
        assert xs[i+n//2]==-xs[i]%p
        U,V=spaces[i],spaces[i+n//2]
        ys.append(xs[i]*xs[i]%p)
        sums.append(basis(U+V,m,p));ints.append(intersection(U,V,m,p))
    return sums,ints,ys

def polar(spaces,xs,k,m,p):
    if k==1:return fullrank(spaces,xs,1,m,p)
    sums,ints,ys=split(spaces,xs,m,p)
    return polar(sums,ys,k//2,m,p)+polar(ints,ys,k//2,m,p)

def run(N,k,m,a,p,root,trials=20):
    rng=Random(200+N+k+m);xs=[pow(root,i,p) for i in range(N)]
    assert len(set(xs))==N
    records=[]
    for trial in range(trials):
        z=rng.sample(range(p),m)
        sets=[set(rng.sample(range(N),a)) for _ in range(m)]
        spaces=[constraints([i for i,A in enumerate(sets) if x in A],z,p) for x in range(N)]
        actual=fullrank(spaces,xs,k,m,p)
        sums,ints,ys=split(spaces,xs,m,p)
        first=fullrank(sums,ys,k//2,m,p)+fullrank(ints,ys,k//2,m,p)
        lower=polar(spaces,xs,k,m,p)
        assert lower<=first<=actual<=(m-2)*k
        records.append((actual,first,lower))
    print((N,k,m,a,p),'target',(m-2)*k,'actual,one-step,recursive',records,flush=True)
    return records


ZS=[13,31,41,42,62,76,81]
ERRORS=[[4,5,6,11,14],[1,4,9,13,15],[2,3,5,7,15],[1,2,9,11,12],[3,4,6,7,9],[6,7,8,11,12],[0,3,4,10,11]]

def connecting(spaces,xs,k,h,p):
    E=[];O=[];Irows=[];n=len(xs);d=k//2
    for y in range(n//2):
        x=xs[y];Y=x*x%p;U,V=spaces[y],spaces[y+n//2]
        assert xs[y+n//2]==-x%p
        I=intersection(U,V,h,p)
        W=[]
        for W0,sign in [(U,1),(V,-1)]:
            for u in W0:
                if len(basis(W+[u],h,p))==len(W):continue
                W.append(u)
                row=[pow(Y,j,p)*v%p for j in range(d) for v in u]
                E.append(row);O.append([sign*x*v%p for v in row])
        for u in I:Irows.append([pow(Y,j,p)*v%p for j in range(d) for v in u])
    EI=basis(E,h*d,p);II=basis(Irows,h*d,p)
    relation=nullspace(list(map(list,zip(*E))),len(E),p)
    piv=[next(j for j,v in enumerate(row) if v) for row in II]
    free=[j for j in range(h*d) if j not in piv];delta=[]
    for rel in relation:
        v=[sum(rel[i]*O[i][j] for i in range(len(E)))%p for j in range(h*d)]
        for row,j in zip(II,piv):
            c=v[j];v=[(a-c*b)%p for a,b in zip(v,row)]
        delta.append([v[j] for j in free])
    rankdelta=len(basis(delta,len(free),p)) if free else 0
    actual=fullrank(spaces,xs,k,h,p)
    assert actual==len(EI)+len(II)+rankdelta
    return actual,len(EI),len(II),len(delta),len(free),rankdelta

if __name__=='__main__':
    for p,root in [(97,8),(193,64),(257,249),(65537,64)]:
        xs=[pow(root,i,p) for i in range(16)]
        spaces=[constraints([i for i,E in enumerate(ERRORS) if x not in E],ZS,p) for x in range(16)]
        # Gauge the first two polynomial witnesses to zero; H_z -> F^(M-2) is an isomorphism.
        spaces=[[row[2:] for row in U] for U in spaces]
        data=connecting(spaces,xs,8,5,p)
        assert data==((39,20,12,13,8,7) if p==97 else (40,20,12,13,8,8))
        print('p,actual,sum,intersection,carry rows,carry columns,carry rank:',p,*data)

    rng=Random(314159)
    p=97;xs=[pow(8,i,p) for i in range(16)]
    for trial in range(20):
        z=rng.sample(range(p),7)
        agreements=[set(rng.sample(range(16),11)) for _ in range(7)]
        U=[constraints([i for i,A in enumerate(agreements) if x in A],z,p) for x in range(16)]
        U=[[row[2:] for row in W] for W in U]
        result=connecting(U,xs,8,5,p)
        assert result[0]>=result[1]+result[2]
        symmetric=U[:8]+U[:8]
        result=connecting(symmetric,xs,8,5,p)
        assert result[-1]==0 and result[0]==2*result[1]==2*result[2]
    print('20 general identities and 20 antipodal equality cases passed.')
    print('This inequality alone does not prove a proximity gap beyond Johnson.')

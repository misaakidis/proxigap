"""O026h -- L1 FOR SHALLOW PAIR RECORDS IS A THEOREM (finite at conductor 8):  for odd-odd halves with
t = min(v(e2(A)), v(e2(B))) <= 3, the matching depth satisfies m(A,B) <= t + 2.
L1 for shallow pair records, finite at conductor 8: m >= t+3 with t = min(v(e2A), v(e2B)) <= 3 requires
(rho(A), e2(A)) = (y e2(B), y rho(B)) mod w^{t+3}; check the intersections of the truncated images for k = t+3 in 3..6
and whether any common point has an e2-component of depth exactly t (or <= t)."""
import itertools
N=8
def zeta(b):
    F=list(b); s=1
    while s<N:
        for i in range(N):
            if not(i&s): F[i]^=F[i|s]
        s<<=1
    return F
def w8(u,v):
    r=[0]*N
    for i,x in enumerate(u):
        if x:
            for j,y in enumerate(v):
                if y and i+j<N: r[i+j]^=1
    return r
def inv8(u):
    nil=list(u); nil[0]=0; inv=[1]+[0]*7; p=inv[:]
    for _ in range(N):
        p=w8(p,nil)
        if not any(p): break
        inv=[a^b for a,b in zip(inv,p)]
    return inv
add=lambda u,v:[a^b for a,b in zip(u,v)]
Y=zeta([0,1,0,0,0,0,0,0]); pts=[]
for m in itertools.product(range(4),repeat=N):
    if sum(m)%2==0: continue
    e1=[c%2 for c in m]; e2=[0]*N
    for c in range(N):
        if (m[c]*(m[c]-1)//2)%2: e2[(2*c)%N]^=1
        for d in range(c+1,N):
            if (m[c]*m[d])%2: e2[(c+d)%N]^=1
    s3=[0]*N
    for i,x in enumerate(e1):
        if x: s3[(3*i)%N]^=1
    aw=zeta(e1); g=add(w8(aw,aw), w8(zeta(s3),inv8(aw))); e2w=zeta(e2); rho=add(e2w,g)
    pts.append((rho,e2w))
dep=lambda z: next((j for j in range(N) if z[j]),N)
for k in (3,4,5,6):
    t=k-3
    img1={(tuple(r[:k]),tuple(e[:k])) for r,e in pts}
    img2={(tuple(w8(Y,e)[:k]),tuple(w8(Y,r)[:k])) for r,e in pts}
    inter=img1&img2
    bad=[p for p in inter if dep(list(p[1])+[0]*(N-k))<=t]
    print(f"k={k} (t={t}): |img1|={len(img1)} |img2|={len(img2)} |inter|={len(inter)}; common points with v(e2) <= t: {len(bad)}")

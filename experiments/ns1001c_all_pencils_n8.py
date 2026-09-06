"""NS1001 — the first all-pencil census: n = 8, (k, a) = (4, 2), t = 2, over F_q for q in {17, 41, 89} (mu_8 in the prime field) and
q in {9, 25, 49} (mu_8 only in the quadratic extension; Frobenius acts on mu_8 as the dilation x -> x^p).  Every pencil = every 2-dim
subspace Lambda of F_q^4 (the high parts), enumerated by reduced echelon form; T ranges over the 28 two-subsets of mu_8;
T is pierced iff Lambda meets W_T = {C : win(C V_T) = 0} in a line but is not contained in it; the certificate is that line in P(Lambda).
Reports max #pierced sets and max #distinct certificates over all pencils, and the extremal pencils.  Runtime: seconds (q <= 25), ~1 min (q = 49).
The periodic family here: the 4 antipodal pairs (M = 2, N = 4, r = 1, d = 0); rung a = 2 = M is the bracket edge, so by O026 §124(b)
the certificate on the class is affine in e_1(Y) (Möbius), at most 4 values.
"""
import itertools, sys
def field(q):
    p=next(d for d in range(2,q+1) if q%d==0); e=1 if q==p else 2
    if e==1:
        add=lambda x,y:(x+y)%p; mul=lambda x,y:(x*y)%p; neg=lambda x:(-x)%p; inv=lambda x:pow(x,p-2,p)
        elems=list(range(p)); zero,one=0,1
    else:
        nr=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)   # non-residue; F_{p^2} = F_p[i]/(i^2 - nr)
        add=lambda x,y:((x[0]+y[0])%p,(x[1]+y[1])%p); mul=lambda x,y:((x[0]*y[0]+nr*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
        neg=lambda x:((-x[0])%p,(-x[1])%p)
        def inv(x):
            nrm=(x[0]*x[0]-nr*x[1]*x[1])%p; ni=pow(nrm,p-2,p); return ((x[0]*ni)%p,((-x[1])*ni)%p)
        elems=[(a,b) for a in range(p) for b in range(p)]; zero,one=(0,0),(1,0)
    return p,e,add,mul,neg,inv,elems,zero,one
def run(q):
    p,e,add,mul,neg,inv,elems,zero,one=field(q); n=8; k=4; a=2; t=2; hi=4
    def powe(x,m):
        r=one
        for _ in range(m): r=mul(r,x)
        return r
    g=next(x for x in elems if x!=zero and powe(x,8)==one and powe(x,4)!=one)
    mu=[powe(g,i) for i in range(8)]
    def pmul(A,B):
        C=[zero]*(len(A)+len(B)-1)
        for i,x in enumerate(A):
            for j,y in enumerate(B): C[i+j]=add(C[i+j],mul(x,y))
        return C
    def V(T):
        c=[one]
        for x in T: c=pmul(c,[neg(x),one])
        return c
    Ts=list(itertools.combinations(mu,t))
    # window functionals: win(C V_T)_i = sum_u C_{t+i-u} v_u, i=0..a-1 -> rows over F_q of length hi
    rows={}
    for T in Ts:
        v=V(T); rows[T]=[[v[t+i-m] if 0<=t+i-m<=t else zero for m in range(hi)] for i in range(a)]
    def dot(r,c): 
        s=zero
        for x,y in zip(r,c): s=add(s,mul(x,y))
        return s
    # enumerate 2-dim subspaces via RREF: pivot columns (i<j), free entries
    best_p=0; best_c=0; top=[]; maxc=[0]
    for i,j in itertools.combinations(range(hi),2):
        free_i=[c for c in range(hi) if c>i and c!=j]; free_j=[c for c in range(hi) if c>j]
        for vals_i in itertools.product(elems,repeat=len(free_i)):
            for vals_j in itertools.product(elems,repeat=len(free_j)):
                C1=[zero]*hi; C2=[zero]*hi; C1[i]=one; C2[j]=one
                for c,x in zip(free_i,vals_i): C1[c]=x
                for c,x in zip(free_j,vals_j): C2[c]=x
                npier=0; certs=set()
                for T in Ts:
                    w1=[dot(r,C1) for r in rows[T]]; w2=[dot(r,C2) for r in rows[T]]
                    z1=all(x==zero for x in w1); z2=all(x==zero for x in w2)
                    if z1 and z2: continue
                    # rank <= 1 ?  (2 x a with a = 2): single minor
                    m=add(mul(w1[0],w2[1]),neg(mul(w1[1],w2[0])))
                    if m!=zero: continue
                    npier+=1
                    # certificate: the point [lam:mu] of P(Lambda) with lam*w1 + mu*w2 = 0
                    if z2: certs.add(("inf",))
                    else:
                        jj=0 if w2[0]!=zero else 1; gam=neg(mul(w1[jj],inv(w2[jj]))); certs.add(gam)
                key=(npier,len(certs))
                if key>(best_p,best_c): best_p,best_c=key; top=[(C1,C2)]
                elif key==(best_p,best_c): top.append((C1,C2))
                maxc[0]=max(maxc[0],len(certs))
    print(f"q={q} (e={e}): max (#pierced, #certs) = ({best_p}, {best_c}) attained by {len(top)} pencils, e.g. {top[0]}; max #certs over all pencils {maxc[0]}")
    return best_p,best_c,maxc[0]
res={q:run(q) for q in (int(x) for x in sys.argv[1:] or ["17","41","9","25"])}
print(res)

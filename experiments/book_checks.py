from math import lgamma, log2
def lC(n,k):
    return (lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1))/0.6931471805599453

# (1) the condensation arithmetic at the flagship
n=2**20; k=2**19; t=528385; lq=256
EL_dstar = lq*(k-t) + lC(n,t)          # log2 E[Lambda] at delta* (dominant term j=t)
EL_shell = lq*(k-(t-1)) + lC(n,t-1)
print("flagship: n=2^20 k=2^19 t=%d (=129*4096+1)"%t)
print("  log2 E[Lambda] at delta*      = %.1f"%EL_dstar)
print("  log2 E[Lambda] at shell (t-1) = %.1f"%EL_shell)
print("  banked max at shell           = 243.66   -> condensation ratio 2^%.1f"%(243.66-EL_shell))
print("  union bound: 20 + 117.15 = %.2f  (level-2 fibre)  vs budget 128 -> OVER by %.2f bits"%(20+117.15, 20+117.15-128))

# (2) sanity: t-n/2 = t-k = 4097, 2t-n = 8194
print("  t-n/2 = %d   2t-n = %d"%(t-n//2, 2*t-n))

# (3) the 2-unit lemma: Norm_{Q(zeta_u)/Q}(zeta^m - 1) is a power of 2 for ALL m
#     (so every Lagrange/Vandermonde denominator on a 2-power domain is a unit away from 2)
half=8  # u=16
def normfac(u):
    half=u//2
    # multiply (x^j - 1) over the Galois conjugates: norm = prod over primitive embeddings.
    # do it via resultant with x^half+1 using integer arithmetic on companion determinant
    from fractions import Fraction
    P=[1]+[0]*(half-1)+[1] if False else None
    def redP(c):
        c=list(c)
        for i in range(len(c)-1,half-1,-1):
            if c[i]:
                q=c[i]; c[i]=0; c[i-half]-=q
        return c[:half]
    def det_mul(r):
        M=[]; cur=list(r)
        for _ in range(half):
            M.append(cur[:]); cur=redP([0]+cur)
        A=[[Fraction(M[i][j]) for j in range(half)] for i in range(half)]
        d=Fraction(1)
        for i in range(half):
            p=next((r2 for r2 in range(i,half) if A[r2][i]!=0),None)
            if p is None: return 0
            if p!=i: A[i],A[p]=A[p],A[i]; d=-d
            d*=A[i][i]
            for r2 in range(i+1,half):
                f=A[r2][i]/A[i][i]
                for c2 in range(i,half): A[r2][c2]-=f*A[i][c2]
        return int(d)
    out=[]
    for m in range(1,u):
        c=[0]*half
        e=m%u
        if e<half: c[e]+=1
        else: c[e-half]-=1
        c[0]-=1
        N=det_mul(redP(c))
        out.append((m,N))
    return out
for u in (8,16,32):
    res=normfac(u)
    ok=all(N!=0 and abs(N)&(abs(N)-1)==0 for m,N in res)   # nonzero power of 2
    print("  u=%2d : Norm(zeta^m - 1) is a nonzero power of 2 for all m=1..%d : %s"%(u,u-1,ok))

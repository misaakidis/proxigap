from itertools import combinations, product
from fractions import Fraction
import math
# max |Norm_{Q(zeta_u)/Q}(V(zeta))| over ternary v of weight m, V(z)=sum_{j<u/2} v_j z^j
# Norm via resultant with Phi_u. Compare to sparsity-floor bound m^{u/4} and triangle m^{u/2}.
PHI={8:[1,0,0,0,1],12:[1,0,-1,0,1],16:[1]+[0]*7+[1],24:[1,0,0,0,-1,0,0,0,1]}
def normfun(u):
    P=PHI[u]; d=len(P)-1
    def red(c):
        c=list(c)
        for i in range(len(c)-1,d-1,-1):
            if c[i]:
                q=c[i]
                for j in range(d+1): c[i-d+j]-=q*P[j]
        return c[:d]
    def norm(coef):
        r=red(coef); M=[]; cur=r[:]
        for _ in range(d):
            M.append(cur[:]); cur=red([0]+cur)
        A=[[Fraction(M[i][j]) for j in range(d)] for i in range(d)]
        det=Fraction(1)
        for i in range(d):
            piv=next((r2 for r2 in range(i,d) if A[r2][i]!=0),None)
            if piv is None: return 0
            if piv!=i: A[i],A[piv]=A[piv],A[i]; det=-det
            det*=A[i][i]
            for r2 in range(i+1,d):
                f=A[r2][i]/A[i][i]
                for c2 in range(i,d): A[r2][c2]-=f*A[i][c2]
        return int(det)
    return norm,d

print("MAX |Norm(V(zeta))| over ternary weight-m vectors, V of degree < u/2")
print("  vs sparsity-floor bound m^{u/4} (Parseval+AM-GM) and triangle m^{u/2}")
print("   u   m   maxNorm  log2 max   m^{u/4}(log2)  m^{u/2}(log2)  true_exponent(log2 max)/m")
for u in (12,16,24):
    norm,d=normfun(u); half=u//2
    for m in range(2,7,2):
        best=0
        # place m nonzeros among half positions, signs in {+1,-1}; fix v[0]=+1 by symmetry (rotation)
        posset=list(combinations(range(half),m))
        if len(posset)>4000: posset=posset[:4000]
        for pos in posset:
            for signs in product((1,-1),repeat=m-1):
                c=[0]*half
                c[pos[0]]=1
                for idx,s in zip(pos[1:],signs): c[idx]=s
                N=abs(norm(c))
                if N>best: best=N
        b1=(u/4)*math.log2(m); b2=(u/2)*math.log2(m)
        lm=math.log2(best) if best>0 else float('-inf')
        print("  %2d  %d  %8d   %7.2f     %7.2f       %7.2f        %.4f"%(
            u,m,best,lm,b1,b2,lm/m if best>0 else 0))
print()
print("  If true log2(maxNorm) grows like c*m with c < (u/4)/... the accident threshold p > maxNorm")
print("  improves over the sparsity floor. Read the true_exponent column: is it << (u/4)log2(m)/m?")

"""NS1001 §13 — the quotient criterion and the double-counting identity, checked at n = 16 (runtime ~20 s).
Claims:  (a) for a (k+1)-set U and colour gamma, S = U ⊎ A (|A| = a-1) is a monochromatic clique of colour gamma iff
             (f1 + gamma f2)[U] = 0  and  (Q1_U + gamma Q2_U)(y) = 0 for all y in A,  where Qi_U = f_i div V_U (polynomial quotient);
         (b) #P_a(pencil) * C(k+a, k+1) = sum over (k+1)-sets U of #{(gamma, A) : A ⊆ mu_n \ U, |A| = a-1, conditions of (a)}  (each clique
             counted once per (k+1)-subset), with gamma ranging over all of F_p for null U (f1[U] = f2[U] = 0) and over the single value
             c(U) = -f1[U]/f2[U] otherwise.
Instances: n = 16, p = 97, (k,a) = (8,3) and (8,4); random pencils, a hidden-codeword pencil, the two-term line; #P by direct window enumeration.
"""
import itertools, random
random.seed(3)
p=97; n=16
g=next(x for x in range(2,p) if pow(x,n,p)==1 and pow(x,n//2,p)!=1); L=[pow(g,i,p) for i in range(n)]
def pmul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B): C[i+j]=(C[i+j]+a*b)%p
    return C
def pdivmod(A,B):  # A, B coefficient lists (low to high), B monic
    A=A[:]; q=[0]*max(1,len(A)-len(B)+1)
    for i in range(len(A)-len(B),-1,-1):
        c=A[i+len(B)-1]%p
        if c:
            q[i]=c
            for j,b in enumerate(B): A[i+j]=(A[i+j]-c*b)%p
    return q,A[:len(B)-1]
def V(T):
    c=[1]
    for x in T: c=pmul(c,[(-x)%p,1])
    return c
def peval(P,x):
    r=0
    for c in reversed(P): r=(r*x+c)%p
    return r
def win(C,T,t,a):
    P=pmul(C,V(T)); return [P[j] if j<len(P) else 0 for j in range(t,t+a)]
def rank1(u,v):
    if all(x==0 for x in u) and all(x==0 for x in v): return False
    return all((u[i]*v[j]-u[j]*v[i])%p==0 for i in range(len(u)) for j in range(len(u)))
def ddiff(f,U):  # divided difference f[U] = sum_{y in U} f(y)/prod_{y' != y}(y - y')
    s=0
    for y in U:
        d=1
        for yp in U:
            if yp!=y: d=(d*(y-yp))%p
        s=(s+peval(f,y)*pow(d,p-2,p))%p
    return s
def check(f1,f2,k,a,label):
    t=n-k-a
    # words as functions: f_i = x^k * C_i (high part only; low part irrelevant)
    C1,C2=f1,f2; F1=[0]*k+C1; F2=[0]*k+C2
    # direct census by windows (rank exactly one)
    P_direct=sum(1 for T in itertools.combinations(L,t) if rank1(win(C1,T,t,a),win(C2,T,t,a)))
    # quotient count
    total=0
    for U in itertools.combinations(L,k+1):
        d1,d2=ddiff(F1,U),ddiff(F2,U)
        VU=V(U); Q1,_=pdivmod(F1,VU); Q2,_=pdivmod(F2,VU)
        rest=[y for y in L if y not in U]
        if d1==0 and d2==0: gammas=range(p)
        elif d2==0: continue
        else: gammas=[(-d1*pow(d2,p-2,p))%p]
        for gam in gammas:
            Q=[(x+gam*y)%p for x,y in zip(Q1,Q2)]
            roots=[y for y in rest if peval(Q,y)==0]
            # exclude rank-0 (correlated) cliques: both windows vanish on T = complement of U ⊎ A  <=> f1, f2 both codewords on S
            for A in itertools.combinations(roots,a-1):
                S=list(U)+list(A); T=[y for y in L if y not in S]
                u,v=win(C1,T,t,a),win(C2,T,t,a)
                if all(x==0 for x in u) and all(x==0 for x in v): continue
                total+=1
    from math import comb
    assert total==P_direct*comb(k+a,k+1), (label,total,P_direct,comb(k+a,k+1))
    print(f"{label}: (k,a)=({k},{a}) #P = {P_direct}; sum over (k+1)-sets of (gamma, A) pairs = {total} = #P * C({k+a},{k+1})")
for (k,a) in ((8,3),(8,4)):
    hi=n-k; t=n-k-a
    for r in range(2):
        check([random.randrange(p) for _ in range(hi)],[random.randrange(p) for _ in range(hi)],k,a,f"random pencil {r}")
    # hidden-codeword pencil: f2 = (1 + x) * f1 -type common factor, f1 random
    f1=[random.randrange(p) for _ in range(hi-1)]+[0]; f2=pmul(f1[:-1],[1,1]); check(f1,f2,k,a,"common-factor pencil")
    if a==4:
        C1=[0]*hi; C1[2]=1; C1[t+2]=(-1)%p; C2=[0]*hi; C2[0]=1; check(C1,C2,k,a,"two-term line X^2 - X^{t+2} vs x^k")
print("NS1001 §13 quotient criterion and double-counting identity hold at n = 16")

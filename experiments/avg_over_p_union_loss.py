# Union-bound lossiness: #{zeta: p|N1 and p|N2} (any embedding) vs excess(p,n) (fixed 3P).
import numpy as np, itertools, math
def isp(m):
    d=2
    while d*d<=m:
        if m%d==0:return False
        d+=1
    return m>=2
def sub(n,p):
    for g in range(2,p):
        z=pow(g,(p-1)//n,p); S=[pow(z,i,p) for i in range(n)]
        if len(set(S))==n: return np.array(S,dtype=np.int64)
    raise RuntimeError
def count_p_divides(p,n):
    """#{zeta in mu_n^6 : p|N(F1) and p|N(F2)} and excess (fixed embedding)."""
    mu=sub(n,p)                       # mu_n(F_p), mu[j]=w^j
    units=[k for k in range(1,n) if math.gcd(k,n)==1]   # Galois group (Z/n)^*
    # For each embedding k: F1_k(zeta)=0 iff sum mu[k*alpha_i] = sum mu[k*beta_i].
    # Enumerate a in mu^3 -> (s_k, q_k) for all k; then a zeta=(a,b) has p|N1 iff exists k: s_k(a)=s_k(b).
    # Build for each a the vector of s_k over embeddings; p|N1 iff the sets overlap. Too heavy to do exactly
    # over all pairs; instead count via: for fixed embedding k, indicator sets, then inclusion is hard.
    # Simpler exact: #{p|N1 & p|N2} = #{(a,b): exists k1 s_{k1}(a)=s_{k1}(b) and exists k2 q_{k2}(a)=q_{k2}(b)}
    # Compute per-a signatures.
    A=list(itertools.product(range(n),repeat=3))   # exponent triples
    S=np.zeros((len(A),len(units)),dtype=np.int64)  # s_k(a)=sum mu[k*alpha]
    Q=np.zeros((len(A),len(units)),dtype=np.int64)  # q_k(a)=sum mu[2k*alpha]  (F2 uses squares)
    mu2=mu  # mu[j]=w^j; F2 term a_i^2 = w^{2 alpha}; under embedding k -> w^{2k alpha}
    for ai,a in enumerate(A):
        for ki,k in enumerate(units):
            S[ai,ki]=(mu[(k*a[0])%n]+mu[(k*a[1])%n]+mu[(k*a[2])%n])%p
            Q[ai,ki]=(mu[(2*k*a[0])%n]+mu[(2*k*a[1])%n]+mu[(2*k*a[2])%n])%p
    # p|N1 for zeta=(a,b): exists k with S[a,k]==S[b,k]
    # p|N2: exists k with Q[a,k]==Q[b,k]
    # excess (fixed embedding k=1, i.e. units index of k=1): S[a,0]==S[b,0] and Q[a,0]==Q[b,0], nondiagonal
    na=len(A)
    # do it in blocks to bound memory
    both=0; onlyfixed=0
    k1=units.index(1)
    for i in range(na):
        s_i=S[i]; q_i=Q[i]
        eqS=(S==s_i).any(axis=1)      # p|N1 for (a_i,b)
        eqQ=(Q==q_i).any(axis=1)
        both+=int((eqS&eqQ).sum())
        # fixed embedding excess numerator (includes diagonal)
        onlyfixed+=int(((S[:,k1]==s_i[k1])&(Q[:,k1]==q_i[k1])).sum())
    return both, onlyfixed
print("union-bound per-prime lossiness (n=16):  #{p|N1 & p|N2} vs #{fixed-embedding V-count}")
print(f"  {'n':>3} {'p':>6} {'#(p|N1&p|N2) anyembed':>22} {'#V fixed-embed':>16} {'ratio':>7} {'phi(n)':>7}")
for (p,n) in [(257,16),(337,16),(97,16)]:
    if not isp(p) or (p-1)%n: 
        print('skip',p,n); continue
    both,fixed=count_p_divides(p,n)
    import sympy
    print(f"  {n:>3} {p:>6} {both:>22} {fixed:>16} {both/fixed:>7.2f} {int(sympy.totient(n)):>7}")

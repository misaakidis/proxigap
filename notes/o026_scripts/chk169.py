# Checks for §169: (i) two-point functional at non-polygon points: zero-fibre on n-subsets of mu_N is <= C(N,n)/(N+1-n), and the recursion identity
# n*#{S: phi(W_S)=0} = #{(S'',x): x = v1(S'')/v0(S''), x in mu_N \ S''} when v0=v1=0 never happens. (ii) layer-1 recursion count identity.
import itertools, random, sympy
from math import comb
N=32; n=7
p=sympy.nextprime(random.randrange(2**40,2**41))
while (p-1)%N: p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//N,p)
while pow(g,N//2,p)==1: g=pow(random.randrange(2,p-1),(p-1)//N,p)
mu=[pow(g,a,p) for a in range(N)]; inv=lambda x: pow(x,p-2,p)
u1,u2=random.randrange(p),random.randrange(p); c=random.randrange(1,p)
def w(u,S): 
    r=1
    for a in S: r=r*(u-mu[a])%p
    return r
def phi(S): return (w(u1,S)+c*w(u2,S))%p
zero=sum(1 for S in itertools.combinations(range(N),n) if phi(S)==0)
print("two-point non-polygon: zero-fibre %d of C(%d,%d)=%d ; bound C/(N+1-n)=%.1f"%(zero,N,n,comb(N,n),comb(N,n)/(N+1-n)))
# make a structured case: choose c so that many S vanish? phi=0 <=> w1/w2 = -c: pick c from a random S
S0=random.sample(range(N),n); c=(-w(u1,S0)*inv(w(u2,S0)))%p
zero=sum(1 for S in itertools.combinations(range(N),n) if phi(S)==0)
print("two-point non-polygon, c tuned to one set: zero-fibre %d (bound %.1f)"%(zero,comb(N,n)/(N+1-n)))
# recursion identity: n*#{S} = #{(S'',x)}
cnt=0
for S2 in itertools.combinations(range(N),n-1):
    v0=phi(S2); v1=(u1*w(u1,S2)+c*u2*w(u2,S2))%p
    if v0==0: continue
    x=v1*inv(v0)%p
    if x in mu and mu.index(x) not in S2: cnt+=1
print("recursion: n*zero = %d, #(S'',x) = %d"%(n*zero,cnt))
# polygon points: u1,u2 labels -> collapse term
u1,u2=mu[3],mu[11]; c=random.randrange(1,p)
zero=sum(1 for S in itertools.combinations(range(N),n) if phi(S)==0)
both=sum(1 for S in itertools.combinations(range(N),n) if 3 in S and 11 in S)
print("two-point at polygon points: zero-fibre %d ; sets containing both %d ; bound C/(N+1-n)+both = %.1f"%(zero,both,comb(N,n)/(N+1-n)+both))

# R_2 = #{(s1,s2,s3,s4): lam(s1)lam(s2)=lam(s3)lam(s4)} (ordered) for lam(s)=(y1-s)/(y2-s), s in mu_N labels, structured vs random y.
import random, sys, sympy
from collections import Counter
N=int(sys.argv[1])
p=sympy.nextprime(random.randrange(2**60,2**61))
while (p-1)%(2*N): p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//(2*N),p)
while pow(g,N,p)==1: g=pow(random.randrange(2,p-1),(p-1)//(2*N),p)
mu2N=[pow(g,a,p) for a in range(2*N)]; muN=[mu2N[2*a] for a in range(N)]
inv=lambda x: pow(x,p-2,p)
def R2(y1,y2):
    lam=[(y1-s)*inv((y2-s)%p)%p for s in muN]
    C=Counter(lam[i]*lam[j]%p for i in range(N) for j in range(N))
    return sum(v*v for v in C.values())
triv=2*N*N-N
print("N=%d trivial R2 = 2N^2-N = %d"%(N,triv))
print("random:",[R2(random.randrange(p),random.randrange(p)) for _ in range(3)])
print("antipodal y2=-y1:",R2(mu2N[1],(-mu2N[1])%p))
print("polygon odd (1,3),(1,5),(1,9):",[R2(mu2N[1],mu2N[b]) for b in (3,5,9)])
print("polygon odd/label (1,2):",R2(mu2N[1],mu2N[2]))
print("y2=1/y1 (inverse), y1 random:",(lambda y: R2(y,inv(y)))(random.randrange(2,p)))
print("y2=1/y1, y1 = zeta_{4N}-ish random polygon-square root: skip")

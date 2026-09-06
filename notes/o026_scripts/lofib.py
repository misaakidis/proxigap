# max fibre of the subset-product Prod_{s in S} (y1-s)/(y2-s) over k-subsets S of mu_N (labels), in F_p, for structured vs random (y1,y2).
import itertools, random, sys, sympy
from collections import Counter
N=int(sys.argv[1]); k=int(sys.argv[2]); trials=int(sys.argv[3]) if len(sys.argv)>3 else 3
p=sympy.nextprime(random.randrange(2**60,2**61))
while (p-1)%(2*N): p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//(2*N),p)
while pow(g,N,p)==1: g=pow(random.randrange(2,p-1),(p-1)//(2*N),p)
mu2N=[pow(g,a,p) for a in range(2*N)]; muN=[mu2N[2*a] for a in range(N)]  # labels = squares
inv=lambda x: pow(x,p-2,p)
def maxfibre(y1,y2):
    lam=[(y1-s)*inv((y2-s)%p)%p for s in muN]
    C=Counter()
    for S in itertools.combinations(range(N),k):
        pr=1
        for i in S: pr=pr*lam[i]%p
        C[pr]+=1
    m=C.most_common(1)[0][1]; return m, len(C)
from math import comb, log2
tot=comb(N,k)
print("N=%d k=%d subsets=%d (2^%.1f)"%(N,k,tot,log2(tot)))
print("random y:", [ "%d/%d"%maxfibre(random.randrange(p),random.randrange(p)) for _ in range(trials)])
print("y2=-y1 (antipodal):", "%d/%d"%maxfibre(mu2N[1],(-mu2N[1])%p))
print("y1,y2 odd polygon points (not labels):", [ "%d/%d"%maxfibre(mu2N[a],mu2N[b]) for a,b in [(1,3),(1,5),(1,7),(3,9)]])
print("y1 odd polygon, y2 random:", "%d/%d"%maxfibre(mu2N[1],random.randrange(p)))
print("y1=zeta_{4N}? use y1 = sqrt of polygon point: skip")

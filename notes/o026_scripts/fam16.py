import itertools, random, sympy, sys
from collections import defaultdict, Counter
N=int(sys.argv[1]) if len(sys.argv)>1 else 16; H=N//2
p=sympy.nextprime(random.randrange(2**60,2**61))
while (p-1)%N: p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//N,p)
while pow(g,H,p)==1: g=pow(random.randrange(2,p-1),(p-1)//N,p)
mu=[pow(g,a,p) for a in range(N)]; inv=lambda x: pow(x,p-2,p)
cs=[c for c in itertools.combinations(range(N),4) if all((a+H)%N not in c for a in c)]
E={}
for c in cs:
    xs=[mu[a] for a in c]
    e1=sum(xs)%p; e2=sum(xs[i]*xs[j] for i in range(4) for j in range(i+1,4))%p
    e3=sum(xs[i]*xs[j]*xs[k] for i in range(4) for j in range(i+1,4) for k in range(j+1,4))%p
    e4=xs[0]*xs[1]*xs[2]*xs[3]%p
    E[c]=((e1,(-e3)%p,(e2*e3-e1*e4)%p))
def linekey(J1,J2):
    n=((J1[1]*J2[2]-J1[2]*J2[1])%p,(J1[2]*J2[0]-J1[0]*J2[2])%p,(J1[0]*J2[1]-J1[1]*J2[0])%p)
    if n==(0,0,0): return None
    for k in range(3):
        if n[k]: s=inv(n[k]); return tuple(x*s%p for x in n)
lines=defaultdict(set)
for c1,c2 in itertools.combinations(cs,2):
    k=linekey(E[c1],E[c2])
    if k: lines[k].add(c1); lines[k].add(c2)
bym=defaultdict(list)
for k,S in lines.items(): bym[len(S)].append((k,sorted(S)))
print("N=%d lines by number of sets:"%N,sorted((m,len(v)) for m,v in bym.items()))
for m in sorted(bym):
    if m<=4: continue
    k,S=bym[m][0]
    print("--- m=%d  line normal=%s"%(m,k))
    for c in S: print("   ",c, "sum=%d"%(sum(c)%N))

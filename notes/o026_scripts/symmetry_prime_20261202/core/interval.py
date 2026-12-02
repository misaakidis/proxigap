"""(a) An odd interval window W_m = {1,3,..,2^m-1} in (Z/N)^x contains no full coset of any U_j = {k = 1 mod 2^j}, j<n,
    and every dilate uW_m is again a section of U_m: no Galois twist turns it into a ball.
(b) Heights per set: bad pair-free T (odd power sums p_k(T)=0 mod p for k in W) forces h_o*b <= (N/4)log2(s)
    i.e. s >= s* = 2^(4 h_o b / N). Exhaustive check by meet-in-the-middle at N=32."""
import itertools, math
from collections import defaultdict
def check_a(n,m):
    N=2**n; W={k for k in range(1,2**m,2)}
    for j in range(2,n):
        for c in range(1,2**j,2):
            coset={k for k in range(1,N,2) if k%2**j==c}
            if coset<=W: return False
    for u in range(1,N,2):
        if len({(u*k)%(2**m) for k in W})!=len(W): return False
    return True
print("(a) no coset inside, dilates stay sections:",all(check_a(n,m) for n in range(4,11) for m in range(2,n)))

def census(N,p,ks):
    g=next(x for x in range(2,p) if pow(x,(p-1)//N,p)!=1 and pow(pow(x,(p-1)//N,p),N//2,p)!=1)
    z=pow(g,(p-1)//N,p); assert pow(z,N//2,p)==p-1
    half=N//2; L=half//2
    def side(idx):
        out=defaultdict(list)
        for choice in itertools.product((0,1,-1),repeat=len(idx)):
            v=tuple(sum(c*pow(z,(e*k)%N,p) for c,e in zip(choice,idx))%p for k in ks)
            out[v].append(sum(1 for c in choice if c))
        return out
    A=side(range(L)); B=side(range(L,half))
    mins=None; nbad=0
    for v,sa in A.items():
        w=tuple((-x)%p for x in v)
        if w in B:
            for a in sa:
                for b in B[w]:
                    s=a+b
                    if s==0: continue
                    nbad+=1; mins=s if mins is None else min(mins,s)
    return nbad,mins
N=32
for p in (97,193,257,449,577,7681,12289):
    for ho in (1,2,3):
        ks=[2*i+1 for i in range(ho)]
        b=math.log2(p); sstar=2**(4*ho*b/N)
        nb,ms=census(N,p,ks)
        print(f"N={N} p={p:5d} b={b:5.2f} h_o={ho}: bad pair-free sets={nb:8d}  min s={ms}  bound s*={sstar:6.2f}  ok={ms is None or ms>=sstar}")

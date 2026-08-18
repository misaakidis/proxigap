"""ALGORITHM E, ground truth: EXHAUSTIVE ternary check at model scales.
For h = 8, 16 enumerate all 3^h ternary eps and test sum eps_i alpha^i = 0 mod p.
This is the certificate LLL cannot give (LLL upper-bounds lambda_1; we need emptiness).
Design scaling log2 p ~ n = 2h, so the certificate floor p^{2/h} = 16 at every level.
"""
import itertools, math
def is_prime(x):
    if x<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x%q==0: return x==q
    d,r=x-1,0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y=pow(a,d,x)
        if y in (1,x-1): continue
        for _ in range(r-1):
            y=y*y%x
            if y==x-1: break
        else: return False
    return True
def find_p(n,bits):
    k=(1<<bits)//n
    while True:
        p=k*n+1
        if is_prime(p): return p
        k+=1
def find_alpha(p,n):
    g=2
    while True:
        a=pow(g,(p-1)//n,p)
        if pow(a,n,p)==1 and pow(a,n//2,p)!=1: return a
        g+=1

for n in (16,32):
    h=n//2; p=find_p(n,n); a=find_alpha(p,n)
    pw=[pow(a,i,p) for i in range(h)]
    found={}
    # meet in the middle for h=16 to stay fast; direct for h=8
    half=h//2
    from collections import defaultdict
    tbl=defaultdict(list)
    for e in itertools.product((-1,0,1),repeat=half):
        v=sum(c*pw[i] for i,c in enumerate(e))%p
        tbl[v].append(e)
    hits=[]
    for e in itertools.product((-1,0,1),repeat=h-half):
        v=sum(c*pw[half+i] for i,c in enumerate(e))%p
        for e1 in tbl.get((-v)%p,()):
            full=e1+e
            if any(full): hits.append(full)
    wts=sorted(set(sum(1 for x in t if x) for t in hits))
    print(f"n={n:>3} h={h:>3} p={p} (log2 {math.log2(p):.2f})  p^(2/h)={p**(2/h):.2f}")
    print(f"    ternary relations found: {len(hits)}   weights present: {wts[:12]}"
          + ("" if not wts else f"   MIN WEIGHT = {wts[0]}"))
    if hits:
        m=min(hits,key=lambda t: sum(1 for x in t if x))
        print(f"    a minimal one: weight {sum(1 for x in m if x)}, support {[i for i,x in enumerate(m) if x]}")
    print()

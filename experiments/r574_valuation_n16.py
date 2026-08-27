import itertools
from math import comb
from collections import Counter
# work in Z[x]/(x^8+1)  (n=16)
N,H=16,8
def e3vec(xs):
    c=[0]*H
    for a,b,d in itertools.combinations(xs,3):
        s=(a+b+d)%N
        if s<H: c[s]+=1
        else:   c[s-H]-=1
    return c
def wval(c):                       # v_q of sum c_i x^i, computed mod 2 via x=1+w
    v=[0]*H
    for i,ci in enumerate(c):
        if ci%2:
            for r in range(H):
                if r<=i and comb(i,r)%2: v[r]^=1
    for i,b in enumerate(v):
        if b: return i
    return H                        # >= H  means divisible by 2
def full_val(c):                    # total v_q, descending through powers of 2
    depth=0; c=c[:]
    while True:
        r=wval(c)
        if r<H: return depth*H+r
        if all(x==0 for x in c): return None   # exactly zero
        c=[x//2 for x in c]; depth+=1

pf=[]
for xs in itertools.combinations(range(N),6):
    S=set(xs)
    if any(((x+H)%N) in S for x in xs): continue
    pf.append(xs)
vals=Counter(); zero=0
for xs in pf:
    fv=full_val(e3vec(xs))
    if fv is None: zero+=1
    else: vals[fv]+=1
print("pair-free m=6 at n=16: %d configs"%len(pf))
print("  v_q(e_3(U)) distribution:", dict(sorted(vals.items())))
print("  configurations with e_3(U) = 0 :", zero)
print("  max depth reached: %d   (height cap h*log2 C(6,3) = 8*%.2f = %.1f)"
      %(max(vals), __import__('math').log2(20), 8*__import__('math').log2(20)))
print("\n  => the mod-2 ladder sees depth < 8; survivors are exactly those with 2 | e_3(U):",
      sum(v for k,v in vals.items() if k>=H), "configs")

# R641 -- THE PAIR-SIBLING THEOREM: |B| = 2 collapses the sibling system to two conditions
#         on A alone; exhaustive delta-sweeps at m = 16, 32; the family mutation; the first
#         safety kills at conductor 64.
#
#  (1) [P, verified] REDUCTION: B = {b, b+delta} =>  sibling system  <=>
#         (P1)  e3(A) = x^{2b+delta+1} f_A     (A an EIGENSET of the triple-digest)
#         (P2)  (1 + x^delta) e2(A) = 0        (v(e2(A)) >= m - 2^{v2(delta)})
#  (2) [P] COCYCLE RIGIDITY: for every unit u,  sig3(u)/u = 1 + u_1 w^2  (mod w^4);
#      hence v(sig3(u) + u^3) >= 4 on units.  Digit laws: the carry bracket is a unit
#      iff |A| = 0,3 (mod 4); and v(f_A) = delta+1 (mod 2).
#  (3) [exhaustive] SWEEPS (m=16 python; m=32 via r641_pairsweep.rs -> pair_hits.txt):
#      delta odd: two 12-element solutions at BOTH conductors, but the family MUTATES
#      (mixed-parity at 16, all-odd at 32 -- forced by a monomial count: <= k(k+1)/2
#      closed pair-sums cannot cover the m/2 socle ones once m >= 32);
#      delta = 2, 4 (mod-4 classes): EMPTY at both; delta in {8,16}: the CUBE x^rho w^{m-3},
#      conductor-uniform.  Both-odd probe (|B| = 1: e2 = e3 = 0): empty at 32.
#  (4) [P, verified] ALL-ODD REDUCTION: A all-odd solves (P1),(P2) with delta odd at m
#      <=>  Y = (A-1)/2 satisfies  e3(Y) = f_Y  and  e2(Y) = 0  at m/2.
#      The EIG tower is self-similar; conductor 16 has exactly two Y's, conductor 8 none.
#  (5) [P, verified] CUBE RECURSION: with z = x^{2^e}, e not in bits(k):
#         e3(cube(k + 2^e)) = w^{2^e} [ (1+z+z^2) e3(cube k) + z w^k e2(cube k) ].
#  (6) [verified] The six sporadic h = 64 collisions built from the m = 32 solutions are
#      genuine and ALL KILLED mod 4 -- first safety probes at conductor 64.
#
#  Run: rustc -O r641_pairsweep.rs -o r641_pairsweep && ./r641_pairsweep > pair_hits.txt
#       python3 r641_pairsibling.py [pair_hits.txt]
from itertools import combinations
import random, sys, os

def rot(a,k,H):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
def mul(a,b,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=rot(b,i,H)
    return o
def e2m(S,H):
    e=0
    for x,y in combinations(S,2): e^=1<<((x+y)%H)
    return e
def e3m(S,H):
    e=0
    for T in combinations(S,3): e^=1<<(sum(T)%H)
    return e
def indm(S,H):
    f=0
    for s in S: f^=1<<s
    return f
def sup(f,H): return [s for s in range(H) if (f>>s)&1]
def sig3(a,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=1<<((3*i)%H)
    return o
def val(mask,H):
    if mask==0: return H
    return min(k for k in range(H) if sum(1 for s in range(H) if (mask>>s)&1 and (s&k)==k)%2)

# (1) reduction
m=16; random.seed(5)
for _ in range(2000):
    A=random.sample(range(m),random.randint(1,m-1)); d=random.randint(1,m-1); B=[0,d]
    E=e3m(A,m)^rot(mul(indm(A,m),e2m(B,m),m),1,m)
    O=rot(e3m(B,m),1,m)^mul(indm(B,m),e2m(A,m),m)
    P1=e3m(A,m)^rot(indm(A,m),(d+1)%m,m)
    P2=e2m(A,m)^rot(e2m(A,m),d,m)
    assert (E==0 and O==0)==(P1==0 and P2==0)
print("(1) |B|=2 reduction <=> (P1)&(P2): 2000/2000")

# (2) cocycle rigidity
M=32; random.seed(9); worst=99
for _ in range(5000):
    u=random.getrandbits(M)
    if bin(u).count('1')%2==0: u^=1<<random.randrange(M)
    worst=min(worst,val(sig3(u,M)^mul(mul(u,u,M),u,M),M))
assert worst>=4
print(f"(2) min v(sig3(u)+u^3) over 5000 random units, m=32: {worst} (>=4)")

# (3) m=16 exhaustive sweep
print("(3) m=16 pair-sibling solutions (proper):")
for d in (1,2,4,8):
    out=[f for f in range(1,(1<<m)-1)
         if e3m(sup(f,m),m)==rot(f,(d+1)%m,m) and (e2m(sup(f,m),m)^rot(e2m(sup(f,m),m),d,m))==0]
    print(f"    delta={d}: {len(out)} solutions, sizes {sorted(set(bin(f).count('1') for f in out))}")

# (4) all-odd reduction + Y census
mY=16
Ys=[y for y in range(1,(1<<mY)-1) if e2m(sup(y,mY),mY)==0 and e3m(sup(y,mY),mY)==indm(sup(y,mY),mY)]
print(f"(4) Y-system at 16: {len(Ys)} solutions; at 8: "
      f"{len([y for y in range(1,255) if e2m(sup(y,8),8)==0 and e3m(sup(y,8),8)==indm(sup(y,8),8)])}")

path=sys.argv[1] if len(sys.argv)>1 else 'pair_hits.txt'
if not os.path.exists(path):
    print(f"[skip m=32/h=64 checks: no {path}]"); sys.exit(0)
sweep={}
for line in open(path):
    d,f=line.split(); d=int(d); f=int(f,16)
    if f not in (0,(1<<32)-1): sweep.setdefault(d,set()).add(f)
lift={0}
lifted=set()
for y in Ys:
    a=0
    for s in sup(y,mY): a|=1<<((2*s+1)%32)
    lifted.add(a)
assert lifted==sweep.get(1,set())
print("    m=32 delta=1 solutions = lifts 2Y+1 of the two conductor-16 Y's: OK")
assert 2 not in sweep and 4 not in sweep and 0 not in sweep
print("    delta=2,4 and the both-odd probe: EMPTY at m=32")

# (5) cube recursion
def wp(k,H):
    o=1
    for _ in range(k): o=mul(o,0b11,H)
    return o
def cube(k,H):
    su=0; s=k
    while True:
        su^=1<<(s%H)
        if s==0: break
        s=(s-1)&k
    return su
random.seed(2); ok=True
for _ in range(50):
    bits=random.sample(range(5),random.randint(1,4)); k=sum(1<<b for b in bits)
    e=random.choice([b for b in range(5) if not (k>>b)&1]); z=rot(1,1<<e,M)
    lhs=e3m(sup(cube(k|(1<<e),M),M),M)
    br=mul(1^z^mul(z,z,M),e3m(sup(cube(k,M),M),M),M)^mul(mul(z,wp(k,M),M),e2m(sup(cube(k,M),M),M),M)
    ok=ok and lhs==mul(wp(1<<e,M),br,M)
assert ok
print("(5) cube e3-recursion: 50/50")

# (6) h=64 kill
def E_mod4(S,H):
    c=[0]*H
    for T in combinations(S,3):
        e=sum(T)%(2*H)
        if e<H: c[e]=(c[e]+1)%4
        else: c[e-H]=(c[e-H]-1)%4
    return c
def kill(S,H):
    f=indm(S,H); e2=e2m(S,H); c=E_mod4(S,H)
    assert all(x%2==0 for x in c)
    tgt=0
    for r,x in enumerate(c):
        if (x//2)%2: tgt^=1<<r
    basis=[]
    for s in S:
        r=rot(e2,s,H)^rot(f,2*s,H)^(1<<((3*s)%H))
        for b in basis: r=min(r,r^b)
        if r: basis.append(r); basis.sort(reverse=True)
    t=tgt
    for b in basis: t=min(t,t^b)
    return t!=0
H=64; nk=0; tot=0
cases=[(1,a) for a in sweep.get(1,())]+[(d,f) for d in (8,16) for f in sweep.get(d,())]
seen=set()
for d,a in cases:
    S=tuple(sorted([2*s for s in sup(a,32)]+[1,(2*d+1)%64]))
    if S in seen: continue
    seen.add(S); tot+=1
    assert e3m(list(S),H)==0
    nk+=kill(list(S),H)
print(f"(6) new sporadic h=64 collisions: {tot}, KILLED mod 4: {nk}/{tot}")

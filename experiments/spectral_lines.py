import random, math
random.seed(4)
m=16; cond=32
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(v):
    cur=v[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        pr=negmulmod(cur,neg,mm)
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def ordmod(q,n):
    o=1;x=q%n
    while x!=1: x=x*q%n; o+=1
    return o
QS=[3,5,7,11,13,17,19,23,29,31,37,41,53,97,113,193,257]
S=40000
from collections import Counter
vq=dict((q,Counter()) for q in QS)
for _ in range(S):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if not any(v): continue
    N=abs(tower_norm(v))
    for q in QS:
        t=0
        while N%q==0: N//=q; t+=1
        vq[q][t]+=1
print(f"THE SPECTRAL LINES of the m=16 crystal (conductor 32): {S} random ternary norms")
print(f"selection rule: f_q = ord_32(q) must divide v_q(N);  occupancy P[q | N] ~ (m/f_q)/q^f_q")
print(f"{'q':>4} {'level':>6} {'f_q':>4} {'observed v_q values':>22} {'rule ok':>8} {'P[q|N] obs':>11} {'pred':>10} {'random-int 1/(q-1)':>18}")
for q in QS:
    lvl=(q-1)&-(q-1); lvl=lvl.bit_length()-1
    f=ordmod(q,cond)
    vals=sorted(t for t in vq[q] if t>0)
    ok=all(t%f==0 for t in vals)
    tot=sum(vq[q].values())
    pocc=1-vq[q][0]/tot
    pred=(m/f)/q**f if q**f<10**14 else 0.0
    print(f"{q:>4} {lvl:>6} {f:>4} {str(vals[:6]):>22} {'YES' if ok else 'NO!':>8} {pocc:>11.5f} {pred:>10.5f} {1.0/(q-1):>18.5f}")
print("\n(random integers have P[q divides] = 1/q and all exponents allowed;")
print(" the crystal admits q only in f_q-quanta -- low-level primes are depleted by factor ~q^{f-1})")

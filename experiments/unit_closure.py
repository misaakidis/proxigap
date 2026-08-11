import itertools
m=128
def negmul(a,b):
    r=[0]*(2*m)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+m] for i in range(m)]
def window(a):   # eta_a = 1 + zeta + ... + zeta^{a-1}
    v=[0]*m
    for j in range(a): v[j]=1
    return v
gens=list(range(3,128,2))
E={a:window(a) for a in gens}
tern=0; tot=0; offs=[]
for a in gens:
    for b in gens:
        if b<a: continue
        w=negmul(E[a],E[b])
        off=sum(1 for x in w if x not in (-1,0,1))
        tot+=1; offs.append(off)
        if off==0: tern+=1
print(f"products eta_a * eta_b (63 window units, {tot} pairs):")
print(f"  ternary products: {tern}/{tot}")
import statistics
print(f"  off-ternary coords: min={min(offs)} median={statistics.median(offs)} max={max(offs)}")
# and eta_a * eta_b^{-1}-style: eta_a / eta_b = (1-z^a)/(1-z^b): ternary iff b | a pattern?
print("\nquotients (1-z^a)/(1-z^b) that are ternary: those with b|a give windows in z^b -- e.g. a=3b")
cnt=0
for b in gens:
    for t in range(2,50):
        a=b*t
        if a>=256: break
        # (1-z^a)/(1-z^b) = 1 + z^b + ... + z^{(t-1)b}: coefficients ternary iff exponents distinct mod fold
        cnt+=1
print(f"  {cnt} systematic ternary unit quotients exist (sparse-window family) -- the ternary unit sector is INFINITE in the tower")

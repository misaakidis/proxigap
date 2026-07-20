import sys; sys.path.insert(0,'experiments')
from targetE_crude_exponent_stresstest import crude_C, isprime
n=512; tgt=n*n
cands=[q for q in range(tgt//2, tgt*2) if isprime(q) and (q-1)%n==0]
cands.sort(key=lambda q: abs(q-tgt))
vals=[]
for q in cands[:3]:
    fermat = bin(q-1).count('1')==1
    C=crude_C(q,n)
    if C is None: continue
    vals.append(C)
    print(f"n=512 p={q} s/sqrt(p)={n/q**0.5:.3f} C={C:.3f} {'FERMAT' if fermat else ''}",flush=True)
vals.sort(); m=vals[len(vals)//2]
print(f"\nn=512 median C = {m:.3f}")
print(f"increment from n=256 (C=4.968): {m-4.968:.3f}")
print(f"  log model predicts  ~0.70   |   n^(1/3) predicts ~1.40")

"""Mass calibration of the averaged-over-primes theorem at conductor 32 (model of the horizon).
Random hole sets T of size 14 in mu_32 (line (x^20, x^18), minor D = e3 e2 - e4 e1, as in irreg/acc_count_c32.rs).
For each non-exact T: exact norm N(D(T)) in Z[zeta_32] (Bareiss), full factorisation (coreutils factor),
then the mass log2 N split by prime size, the 2-part, and the count of prime-ideal divisors in windows
against the Mertens/Poisson prediction  sum_{p in W, p = 1 mod 32} 16/p  (degree-one primes above p)."""
import random, subprocess, math, sys
sys.path.insert(0, '.')
from ideal_mass_c32 import mul, sub, esym, norm
random.seed(7)
N=32; h=14; S=int(sys.argv[1]) if len(sys.argv)>1 else 300
def exact(T):                        # antipodal union
    s=set(T); return all(((t+16)%32) in s for t in T)
rows=[]
while len(rows)<S:
    T=sorted(random.sample(range(N),h))
    if exact(T): continue
    E=esym(T); D=sub(mul(E[3],E[2]),mul(E[4],E[1]))
    n=abs(norm(D)); assert n!=0
    fs=[int(x) for x in subprocess.run(['factor',str(n)],capture_output=True,text=True).stdout.split(':')[1].split()]
    rows.append((T,n,fs))
bits=[math.log2(n) for _,n,_ in rows]
print("samples",S,"mean log2 N",round(sum(bits)/S,2),"min",round(min(bits),1),"max",round(max(bits),1),"trivial bound",round(16*math.log2(2*364*91),1))
v2=[sum(1 for f in fs if f==2) for _,_,fs in rows]; print("mean v2",round(sum(v2)/S,3))
# mass by prime size (bits), odd primes, with multiplicity
bins={}
for _,_,fs in rows:
    for f in fs:
        if f==2: continue
        b=int(math.log2(f)); bins[b]=bins.get(b,0)+math.log2(f)
print("odd mass per T by prime bit-size:")
for b in sorted(bins): print(" ",b,round(bins[b]/S,3))
# residue class of the odd prime factors mod 32 (split = 1)
cls={}
for _,_,fs in rows:
    for f in set(fs):
        if f==2: continue
        c=f%32; cls[c]=cls.get(c,0)+1
print("distinct odd prime factors by residue mod 32 (per T):",{c:round(v/S,3) for c,v in sorted(cls.items())})
# window counts: number of split prime factors with p in [A,B) per T, vs Mertens prediction  sum 16/p
def pred(A,B):
    s=0.0; 
    import sympy
    return s
for A,B in [(97,2**12),(2**12,2**16),(2**16,2**20),(2**20,2**24),(2**24,2**30)]:
    obs=sum(sum(1 for f in set(fs) if f%32==1 and A<=f<B) for _,_,fs in rows)/S
    # Mertens for primes = 1 mod 32: sum 16/p over A<=p<B ~ (16/16) ln(ln B/ln A)
    m=math.log(math.log(B)/math.log(A))
    print(f"window [2^{math.log2(A):.1f},2^{math.log2(B):.0f}): split prime-ideal divisors per T obs {obs:.3f} vs Mertens {m:.3f}")

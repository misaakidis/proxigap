import math
K=22; MOD=1<<K
def modinv(a,mm): return pow(a,-1,mm)
p5=[pow(5,1<<i,MOD) for i in range(K)]
def dlog5(t):
    th=0; A=1
    for i in range(K-2):
        if (t*modinv(A,MOD))% (1<<(i+3)) != 1:
            th|=1<<i; A=A*p5[i]%MOD
    assert A==t%MOD,(t,)
    return th
# sieve
N=2_000_000
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**0.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
primes=[i for i in range(3,N+1) if sieve[i]]
print(f"crystal coordinates of {len(primes)} odd primes up to {N}: p = sign * 5^theta in Z_2^x")
lte_ok=0;lte_tot=0
from collections import Counter
lev=Counter(); ang=dict()
for p in primes:
    s=1 if p%4==1 else -1
    t=(p if s==1 else -p)%MOD
    th=dlog5(t)
    k=((p-1)&-(p-1)).bit_length()-1
    lev[k]+=1
    if s==1 and th>0:
        v=((th)&-(th)).bit_length()-1
        lte_tot+=1; lte_ok+= (k==2+v)
        # angular unit: bits of odd part above bit0
        u=(th>>v)>>1 & 7
        ang.setdefault(k,Counter())[u]+=1
print(f"\nRADIAL = |ANGULAR|_2:  k(p) = 2 + v_2(theta):  {lte_ok}/{lte_tot} exact")
print(f"\nlevel occupancy vs Gibbs 2^-k:")
n=len(primes)
for k in range(1,13):
    print(f"  k={k:>2}: observed {lev[k]/n:.5f}   predicted {2.0**-k:.5f}")
print(f"\nangular uniformity within levels (odd-part bits mod 8, expect 0.125 each):")
for k in range(2,9):
    c=ang.get(k,Counter()); tot=sum(c.values())
    if tot<400: continue
    devs=[abs(c[u]/tot-0.125) for u in range(8)]
    print(f"  k={k}: n={tot:>6}  max deviation from uniform = {max(devs):.4f}  (sampling sd ~ {math.sqrt(0.125*0.875/tot):.4f})")

"""R113 CHECK 2 -- audit DEEP 'THE CRYSTAL'S TEMPERATURE'.
(a) Q = nB identity, brute-forced on small n.
(b) ground-state manifold: closed shells vs fold-invariant, exact counts.
    NOTE: the exhaustive Q=0 scan is run at n=16 only (C(16,8)=12870);
    n=32 exhaustive (C(32,16)=601M) was started and ABANDONED as infeasible,
    replaced by the structural argument + direct coset enumeration.
(c) the temperature formula dS/dB at t = m, exact log-difference.
(d) sec.4(b)'s 'exactly half the information' claim.
"""
import math, itertools

print("--- (a) Q = n*B, brute force over ALL configurations ---")
ok = True
for k in (3,4):
    n = 2**k
    for bits in range(1<<n):
        c = [(bits>>x)&1 for x in range(n)]
        Q = (n//2)*sum((c[x]-c[(x+n//2)%n])**2 for x in range(n))
        B = sum(1 for x in range(n//2) if c[x]!=c[x+n//2])
        if Q != n*B: ok=False; print("  FAIL",n,bits)
    print(f"  n={n}: all {1<<n} configurations checked")
print(f"  Q == n*B everywhere -> {ok}")

print("\n--- (b) ground-state manifold = closed shells? ---")
for k in (4,):
    n = 2**k
    for t in (n//2, n//4, 6):
        gs = set()
        for M in itertools.combinations(range(n), t):
            S=set(M)
            if all(((x+n//2)%n) in S for x in S): gs.add(frozenset(S))
        shells=set(); strata={}
        for j in range(k):
            d = 2**(k-j)
            cos=[frozenset(range(r,n,2**j)) for r in range(2**j)]
            if t % d: strata[d]=0; continue
            s=set()
            for sel in itertools.combinations(cos, t//d):
                s.add(frozenset().union(*sel) if sel else frozenset())
            strata[d]=len(s); shells |= s
        minimal={frozenset().union(*sel) if sel else frozenset()
                 for sel in itertools.combinations(
                     [frozenset({r,r+n//2}) for r in range(n//2)], t//2)} if t%2==0 else set()
        print(f"  n={n} t={t}: Q=0 count={len(gs)}  union-of-all-shells={len(shells)}  "
              f"H={{0,n/2}}-shells={len(minimal)}  C(n/2,t/2)="
              f"{math.comb(n//2,t//2) if t%2==0 else '-'}")
        print(f"       per-|H| strata {strata} | Q=0 == minimal-H stratum: {gs==minimal} "
              f"| all shells subset of Q=0: {shells<=gs}")

print("\n--- (c) dS/dB at the symmetric point t = m ---")
def lnOmega(m,t,B):
    a2=t-B
    if a2<0 or a2%2: return None
    a=a2//2
    if B>m or a>m-B: return None
    return (math.lgamma(m+1)-math.lgamma(B+1)-math.lgamma(m-B+1)+B*math.log(2)
            +math.lgamma(m-B+1)-math.lgamma(a+1)-math.lgamma(m-B-a+1))
m=2**14; t=m
print(f"  m={m}, t={t} (symmetric); central difference dB=2")
for B in (2,100,1000,m//8,m//4-2,m//4,m//2-2):
    lo,hi=lnOmega(m,t,B-2),lnOmega(m,t,B+2)
    if lo is None or hi is None: continue
    num=(hi-lo)/4.0; pred=math.log((m-B)/B)
    print(f"    B={B:>6}  numeric {num:+.6f}  ln((m-B)/B) {pred:+.6f}  diff {num-pred:+.3e}")
q=m>>7; t2=m-q
print(f"  off-symmetric, t = m - q, q/m = 2^-7:")
for B in (100,m//8,m//4):
    lo,hi=lnOmega(m,t2,B-2),lnOmega(m,t2,B+2)
    if lo is None or hi is None: continue
    num=(hi-lo)/4.0; pred=math.log((m-B)/B)
    print(f"    B={B:>6}  numeric {num:+.6f}  formula {pred:+.6f}  rel.err {(num-pred)/pred:+.4%}")

print("\n--- (d) sec.4(b): ground-state degeneracy vs half the total ---")
n=2**20; q=4096; t=n//2-q
def l2c(N,k): return (math.lgamma(N+1)-math.lgamma(k+1)-math.lgamma(N-k+1))/math.log(2)
tot=l2c(n,t); deg=l2c(n//2,t//2)
print(f"  log2 C(n,t)     = {tot:.4f}")
print(f"  log2 C(n/2,t/2) = {deg:.4f}   (DEEP said ~524256)")
print(f"  total/2         = {tot/2:.4f}")
print(f"  deg - total/2   = {deg-tot/2:+.4f} bits ; ratio {deg/tot:.8f}")

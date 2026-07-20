import numpy as np, math, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup, is_prime

def R3_excess_set(A, p):
    A = np.array(sorted(set(int(a)%p for a in A)), dtype=np.int64)
    s=len(A); sq=(A*A)%p
    ps=((A[:,None]+A[None,:])%p).ravel(); pq=((sq[:,None]+sq[None,:])%p).ravel()
    keys=np.empty(s*s*s,dtype=np.int64)
    for k in range(s):
        keys[k*s*s:(k+1)*s*s]=((ps+A[k])%p)*p+((pq+sq[k])%p)
    _,c=np.unique(keys,return_counts=True)
    return int(np.sum(c.astype(np.int64)**2)) - (6*s**3-9*s**2+4*s)

def crit_primes(s, howmany):
    """primes p = m*s+1 near s^2, several of them."""
    out=[]; base=s  # m near s so p near s^2
    for off in range(0, 40*s):
        for m in (s+off, s-off):
            if m<2: continue
            p=m*s+1
            if is_prime(p): 
                if p not in out: out.append(p)
            if len(out)>=howmany: return out
    return out

print("excess(mu_s) averaged over critical primes (avoids p-specific zeros):")
print(f"{'s':>5} {'#primes':>8} {'mean/s^3':>9} {'median/s^3':>11} {'max/s^3':>8} {'#zero':>6} {'mean/s^2.5':>11}")
data=[]
for v in [4,5,6,7]:
    s=2**v
    prs=crit_primes(s, 12)
    exs=[]
    for p in prs:
        mu=subgroup(p,s)[0]
        exs.append(R3_excess_set(mu,p))
    exs=np.array(exs,dtype=float)
    data.append((s, exs.mean()))
    nz=int(np.sum(exs==0))
    print(f"{s:>5} {len(prs):>8} {exs.mean()/s**3:>9.4f} {np.median(exs)/s**3:>11.4f} {exs.max()/s**3:>8.3f} {nz:>6} {exs.mean()/s**2.5:>11.3f}")

ls=np.array([math.log(d[0]) for d in data]); ly=np.array([math.log(d[1]) for d in data])
A=np.vstack([ls,np.ones_like(ls)]).T
slope=np.linalg.lstsq(A,ly,rcond=None)[0][0]
print(f"\nMEAN excess(mu_s) ~ s^{slope:.3f}   (s^3 = one-d saving; <3 = more than one d; >3 = drifting)")

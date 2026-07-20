import numpy as np, math, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup, find_crit_prime

def R3_excess(A, p):
    """R3(A)=#{sum a=sum b, sum a^2=sum b^2 : a,b in A^3}=sum_{u,v} N(u,v)^2; excess=R3-D3."""
    A = np.array(sorted(set(int(a)%p for a in A)), dtype=np.int64)
    s = len(A); sq = (A*A) % p
    # all triple keys = (sum mod p)*p + (sumsq mod p)
    pair_s  = ((A[:,None]+A[None,:]) % p).ravel()
    pair_sq = ((sq[:,None]+sq[None,:]) % p).ravel()
    allkeys = np.empty(s*s*s, dtype=np.int64)
    for k in range(s):
        ks = ((pair_s + A[k]) % p)
        kq = ((pair_sq + sq[k]) % p)
        allkeys[k*s*s:(k+1)*s*s] = ks*p + kq
    _, counts = np.unique(allkeys, return_counts=True)
    R3 = int(np.sum(counts.astype(np.int64)**2))
    D3 = 6*s**3 - 9*s**2 + 4*s
    return R3, R3 - D3, s

def run():
    print(f"{'s':>5} {'p':>7} | {'excess(mu_s)':>13} {'/s^3':>7} | {'excess(interval)':>17} {'/s^3':>7} | "
          f"{'excess(random)':>15} {'/s^3':>7}")
    rng = np.random.default_rng(12345)
    rows=[]
    for v in [4,5,6,7]:
        p,n,m = find_crit_prime(v); s=n
        # mu_s
        mu = subgroup(p,s)[0]
        _,ex_mu,_ = R3_excess(mu, p)
        # interval [1,s]
        _,ex_iv,_ = R3_excess(list(range(1,s+1)), p)
        # random s-set (average over a few)
        exs=[]
        for _ in range(3):
            rs = rng.choice(np.arange(1,p), size=s, replace=False)
            _,exr,_ = R3_excess(rs, p); exs.append(exr)
        ex_rnd = np.mean(exs)
        rows.append((s,p,ex_mu,ex_iv,ex_rnd))
        print(f"{s:>5} {p:>7} | {ex_mu:>13} {ex_mu/s**3:>7.3f} | {ex_iv:>17} {ex_iv/s**3:>7.3f} | "
              f"{ex_rnd:>15.0f} {ex_rnd/s**3:>7.3f}")
    # exponent fits log(excess)/log(s)
    print("\nExponent fits  excess ~ s^alpha  (log-log slope over the 4 sizes):")
    ls = np.array([math.log(r[0]) for r in rows])
    for lab,idx in [("mu_s",2),("interval",3),("random",4)]:
        y = np.array([math.log(max(r[idx],1e-9)) for r in rows])
        A=np.vstack([ls,np.ones_like(ls)]).T
        slope=np.linalg.lstsq(A,y,rcond=None)[0][0]
        print(f"  {lab:>10}: alpha = {slope:.3f}")
    print("\n(needed lemma: excess(mu_s) ~ s^3 = 'one d' of cancellation below the p^{5/2}/d=n^4 connected triangle)")
run()

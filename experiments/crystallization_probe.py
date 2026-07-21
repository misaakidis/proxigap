"""
Crystallization probe: is the fibre distribution G(z) a liquid or a crystal, and
if it peaks, is the peak COMMENSURATE (z=0 / p1=0 strata, = condensate) or
INCOMMENSURATE (generic z*, = stripe / the open danger)?

For n=2^v, w=2: fibres are z=(p1,p2) in F_p^2, G(z)=#{m-subsets of mu_n : sum=p1, sum of squares=p2}.
We compute the FULL distribution, locate Lambda_max and its argmax, classify it,
compare to the Poisson (counting-generic) prediction, and report the value-distribution
cumulants (all equal to the mean iff Poisson -> cluster expansion converges trivially).

Kotecky-Preiss indicator: if the value distribution is Poisson (kappa_k/mean ~ 1 for all k),
the gas does not crystallize. Deviation of high cumulants = incipient crystallization.
"""
import numpy as np
import itertools, math

def prim_root(p):
    # smallest primitive root mod p
    fac = []
    m = p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError

def roots_of_unity(n, p):
    g0 = prim_root(p)
    g = pow(g0, (p - 1) // n, p)
    assert pow(g, n, p) == 1 and all(pow(g, n // q, p) != 1 for q in (2,) if n % q == 0)
    return np.array([pow(g, i, p) for i in range(n)], dtype=np.int64)

def full_distribution(n, m, p, chunk=1_000_000):
    """Return counts array of length p*p: counts[p1*p+p2] = G(p1,p2)."""
    x = roots_of_unity(n, p)
    x2 = (x * x) % p
    counts = np.zeros(p * p, dtype=np.int64)
    idx_iter = itertools.combinations(range(n), m)
    while True:
        block = list(itertools.islice(idx_iter, chunk))
        if not block: break
        arr = np.array(block, dtype=np.int64)                 # (b, m)
        s1 = x[arr].sum(axis=1) % p
        s2 = x2[arr].sum(axis=1) % p
        enc = s1 * p + s2
        counts += np.bincount(enc, minlength=p * p)
    return counts

def cumulants(vals, K=6):
    """First K cumulants of the empirical value distribution (over ALL fibres)."""
    vals = vals.astype(np.float64)
    N = vals.size
    # central moments
    mean = vals.mean()
    m = [np.mean((vals - mean) ** k) for k in range(K + 1)]  # m[0]=1, m[1]=0
    # cumulants from central moments (kappa_1=mean; kappa_2=m2; kappa_3=m3;
    #  kappa_4=m4-3 m2^2; kappa_5=m5-10 m3 m2; kappa_6=m6-15 m4 m2 -10 m3^2 +30 m2^3)
    k = [0.0] * (K + 1)
    k[1] = mean
    if K >= 2: k[2] = m[2]
    if K >= 3: k[3] = m[3]
    if K >= 4: k[4] = m[4] - 3 * m[2] ** 2
    if K >= 5: k[5] = m[5] - 10 * m[3] * m[2]
    if K >= 6: k[6] = m[6] - 15 * m[4] * m[2] - 10 * m[3] ** 2 + 30 * m[2] ** 3
    return mean, k

def poisson_max_pred(lam, Nfib):
    """Approx max of Nfib iid Poisson(lam): largest k with Nfib * P(X>=k) >~ 1."""
    # tail via survival
    k = max(1, int(lam))
    logNf = math.log(Nfib)
    # P(X=k) = e^-lam lam^k /k!  ; work in logs
    def logpmf(k):
        return -lam + k * math.log(lam) - math.lgamma(k + 1) if lam > 0 else (-math.inf if k>0 else 0.0)
    kk = k
    while logNf + logpmf(kk) > 0:
        kk += 1
        if kk > 10 * (lam + 50): break
    return kk

def analyze(n, m, p):
    counts = full_distribution(n, m, p)
    total = int(counts.sum())
    assert total == math.comb(n, m), (total, math.comb(n, m))
    Lam = int(counts.max())
    zstar = int(counts.argmax())
    p1s, p2s = divmod(zstar, p)
    G00 = int(counts[0])
    A = total / (p * p)
    # classify argmax
    cls = "z=0 (fully commensurate)" if (p1s == 0 and p2s == 0) else \
          ("p1=0 stratum (commensurate)" if p1s == 0 else "GENERIC (incommensurate!)")
    mean, kap = cumulants(counts, 6)
    # condensate reference
    Lam0 = math.comb(n // 4, m // 4) if (m % 4 == 0) else 0
    pm = poisson_max_pred(A, p * p)
    # top fibres
    order = np.argsort(counts)[::-1][:6]
    top = [(int(counts[z]), divmod(int(z), p)) for z in order]
    print(f"\n=== n={n} m={m} p={p}  (A=C(n,m)/p^2={A:.3g}, C(n,m)={total}) ===")
    print(f"  Lambda_max      = {Lam}   at (p1,p2)=({p1s},{p2s})  -> {cls}")
    print(f"  G(0,0)          = {G00}   condensate Lambda_0(4|m) = {Lam0}")
    print(f"  Poisson-max pred= {pm}   (counting-generic expectation)")
    print(f"  Lambda_max / max(Lambda_0, Poisson-pred) = {Lam / max(1,Lam0,pm):.2f}")
    print(f"  value-dist cumulants kappa_k/mean (Poisson=>1.0):")
    print(f"     mean={mean:.4g}  " + "  ".join(f"k{k}={kap[k]/mean:.2f}" for k in range(2,7)))
    print(f"  top fibres (G, (p1,p2)): {top}")
    return dict(n=n,m=m,p=p,Lam=Lam,cls=cls,argmax=(p1s,p2s),A=A,Lam0=Lam0,pm=pm,G00=G00)

if __name__ == "__main__":
    # primes p = 1 mod 32
    # small (dense, A>>1) -> large (A<~1, our regime)
    P32 = [97, 193, 353, 641, 1153, 2113, 3329, 6529]
    for m in (5, 6, 8):
        for p in P32:
            if math.comb(32, m) / (p*p) < 0.02 and p > 1200:
                continue  # too sparse to be informative
            try:
                analyze(32, m, p)
            except Exception as e:
                print(f"  [skip n=32 m={m} p={p}: {e}]")

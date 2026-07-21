#!/usr/bin/env python3
"""
Variance of the excess over the prime ensemble D_v = {p prime : p = 1 mod n, p in [n^2, 4n^2]},
n = 2^v.  Exc(n;p) = R_3(mu_n;p) - D_3(n).

DECISIVE QUESTION: does the RELATIVE variance  Var_p(Exc)/E_p[Exc]^2  decrease with v?
  - decreasing  => self-averaging => Chebyshev gives an "almost all primes" form of Conj:SA
  - bounded/growing => NO concentration; evidence AGAINST Conj:SA (report immediately)

Chebyshev needs the RAW distribution (zeros included):
  P(|Exc - mu| >= k*mu) <= relvar / k^2 .
We also report the conditional-on-nonzero distribution (diagnostic only) and the orbit-count proxy,
since accidents come in scaling orbits: if Exc = (#orbits) x (orbit size) with #orbits ~ Poisson(L),
then relvar ~ 1/L, so relvar tracks the inverse orbit count.
"""
import sys, math, time
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from excess_measure_fit import R3_excess, primes_in, isp, subgroup   # noqa: E402


def collect(v, budget, lo_mult=1, hi_mult=4):
    """Uses the EVEN-SPREAD sampler (see primes_spread): taking the first k primes covers only
    the dense end at large v and fakes self-averaging.  Returns (primes, values, n_available)."""
    n = 1 << v
    ps, avail = primes_spread(n, budget, lo_mult, hi_mult)
    vals = np.array([R3_excess(n, p) for p in ps], dtype=float)
    return ps, vals, avail


def describe(vals, nboot=2000, seed=0):
    a = np.asarray(vals, dtype=float)
    N = len(a)
    mean = a.mean()
    var = a.var(ddof=1) if N > 1 else 0.0
    relvar = var/mean**2 if mean > 0 else float('nan')
    hit = float((a > 0).mean())
    nz = a[a > 0]
    cond_mean = float(nz.mean()) if nz.size else 0.0
    cond_relvar = float(nz.var(ddof=1)/cond_mean**2) if nz.size > 1 and cond_mean > 0 else float('nan')
    tails = {k: int((a > k*mean).sum()) for k in (2, 4, 8)}
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(nboot):
        s = a[rng.integers(0, N, N)]
        m = s.mean()
        if m > 0:
            boots.append(s.var(ddof=1)/m**2)
    ci = (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))) if boots else (float('nan'),)*2
    return dict(N=N, mean=mean, var=var, relvar=relvar, sd=math.sqrt(var),
                mx=float(a.max()), mn=float(a.min()), med=float(np.median(a)),
                hit=hit, cond_mean=cond_mean, cond_relvar=cond_relvar,
                tails=tails, ci=ci)


def main():
    budgets = {4: 60, 5: 60, 6: 80, 7: 80, 8: 60, 9: 24}
    print("="*118)
    print("VARIANCE OF THE EXCESS over D_v = {p = 1 mod n, p in [n^2,4n^2]}")
    print("="*118)
    print(f"  {'v':>2} {'n':>4} {'#p':>4} {'mean':>11} {'sd':>11} {'relvar':>8} "
          f"{'95%CI(relvar)':>18} {'max/mean':>8} {'hit':>5} {'cond.relvar':>11} "
          f"{'#>2m':>5} {'#>4m':>5} {'#>8m':>5}")
    rows = []
    for v in range(4, 10):
        t0 = time.time()
        ps, vals, avail = collect(v, budgets[v])
        d = describe(vals)
        rows.append((v, d))
        print(f"  {v:>2} {1<<v:>4} {f'{d[chr(39)+chr(39)] if False else d['N']}/{avail}':>9} {d['mean']:>11.1f} {d['sd']:>11.1f} "
              f"{d['relvar']:>8.3f} [{d['ci'][0]:>7.3f},{d['ci'][1]:>8.3f}] "
              f"{d['mx']/d['mean'] if d['mean']>0 else float('nan'):>8.2f} {d['hit']:>5.2f} "
              f"{d['cond_relvar']:>11.3f} {d['tails'][2]:>5} {d['tails'][4]:>5} {d['tails'][8]:>5} "
              f" ({time.time()-t0:.0f}s)")
        sys.stdout.flush()

    print()
    print("TREND (the decisive quantity):")
    rv = [d['relvar'] for _, d in rows]
    vs = [v for v, _ in rows]
    print("  relvar by v:      " + "  ".join(f"v={v}:{r:.3f}" for v, r in zip(vs, rv)))
    # fit relvar ~ C * 2^{-beta v}
    ok = [(v, r) for v, r in zip(vs, rv) if r > 0 and np.isfinite(r)]
    if len(ok) >= 2:
        A = np.vstack([[v for v, _ in ok], np.ones(len(ok))]).T
        sl, ic = np.linalg.lstsq(A, np.log2([r for _, r in ok]), rcond=None)[0]
        print(f"  log2(relvar) ~ {sl:+.3f} * v + {ic:.2f}   =>  relvar ~ n^({sl:+.3f})")
        if sl < -0.05:
            print("  => relvar DECREASES with v: SELF-AVERAGING (Chebyshev almost-all-primes available)")
        elif sl > 0.05:
            print("  => relvar GROWS with v: NO concentration -- EVIDENCE AGAINST Conj:SA")
        else:
            print("  => relvar ~ BOUNDED: concentration only up to a constant factor")
    print()
    print("  Chebyshev: P(|Exc-mu| >= k mu) <= relvar/k^2.  With relvar=r at level v, the")
    print("  exceptional set of primes with Exc outside [(1-k)mu,(1+k)mu] has density <= r/k^2.")





# ---- CORRECTED SAMPLER (see notes/variance_of_excess.md 0: the retracted artifact) ----
def primes_spread(n, budget, lo_mult=1, hi_mult=4):
    """Evenly-spread sample across the WHOLE window.  primes_in() returns the FIRST k primes,
    which at large v covers only the dense end of [n^2,4n^2] and FAKES self-averaging
    (v=9 covered only 11% of the ensemble).  Always use this for variance work, and always
    report #p / #available."""
    allp = primes_in(n, 10**9, lo_mult, hi_mult)
    if len(allp) <= budget:
        return allp, len(allp)
    idx = np.unique(np.linspace(0, len(allp)-1, budget).round().astype(int))
    return [allp[i] for i in idx], len(allp)


def main_unbiased(budgets=None):
    budgets = budgets or {4: 60, 5: 60, 6: 80, 7: 80, 8: 90, 9: 40}
    print("UNBIASED (even-spread) sampling across the full ensemble [n^2,4n^2]")
    print(f"  {'v':>2} {'n':>4} {'#p/avail':>10} {'mean':>11} {'relvar':>8} {'hit':>5} {'cond.rv':>8}")
    for v in sorted(budgets):
        n = 1 << v
        ps, avail = primes_spread(n, budgets[v])
        vals = np.array([R3_excess(n, p) for p in ps], dtype=float)
        d = describe(vals, nboot=800)
        print(f"  {v:>2} {n:>4} {f'{len(ps)}/{avail}':>10} {d['mean']:>11.1f} {d['relvar']:>8.3f} "
              f"{d['hit']:>5.2f} {d['cond_relvar']:>8.3f}")
        sys.stdout.flush()




if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "unbiased":
        main_unbiased()
    else:
        main()

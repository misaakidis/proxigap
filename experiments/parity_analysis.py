#!/usr/bin/env python3
"""
Parity structure of relvar(Exc) across levels v.

Series (coverage-controlled): relvar = 9.86, 1.95, 9.43, 2.97, 3.11, 1.02 for v=4..9,
with even v (4,6,8) high and odd v (5,7,9) low.  For v=4..8 coverage is 100%, so these are
EXACT population values of the ensemble D_v -- there is no estimator sampling bias.

relvar is tail-dominated, so we test the mundane explanation FIRST:
  (M1) is the parity just "an outlier prime happens to be present at even v"?
       -> recompute relvar after deleting the single largest Exc (jackknife-max).
  (M2) does Exc correlate with v_2(p-1) (task hypothesis (d))?
  (M3) does Exc correlate with the density p/n^2?
Then fit the even-v and odd-v subsequences separately (job 3).
"""
import sys, math
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from excess_measure_fit import R3_excess, primes_in   # noqa: E402


def v2(m):
    c = 0
    while m % 2 == 0:
        m //= 2; c += 1
    return c


def series(vs=(4, 5, 6, 7, 8)):
    out = {}
    for v in vs:
        n = 1 << v
        ps = primes_in(n, 10**9)          # FULL coverage
        ex = np.array([R3_excess(n, p) for p in ps], float)
        out[v] = (np.array(ps), ex)
        print(f"  v={v} n={n:>4} #p={len(ps):>3} (100%) computed", flush=True)
    return out


def relvar(a):
    a = np.asarray(a, float)
    return a.var(ddof=1)/a.mean()**2 if a.mean() > 0 else float('nan')


def main():
    print("computing full-coverage series (v=4..8)...", flush=True)
    S = series()
    # v=9 from the saved 54%-coverage run if available
    try:
        ex9 = np.load(sys.argv[1]) if len(sys.argv) > 1 else None
    except Exception:
        ex9 = None

    print()
    print("="*104)
    print("(M1) IS THE PARITY DRIVEN BY A SINGLE OUTLIER PRIME?  (jackknife the max)")
    print("="*104)
    print(f"  {'v':>2} {'parity':>6} {'#p':>4} {'relvar':>8} {'max/mean':>9} "
          f"{'relvar w/o max':>15} {'drop factor':>12} {'argmax p':>10} {'v2(p-1)':>8} {'p/n^2':>7}")
    rows = []
    for v in sorted(S):
        ps, ex = S[v]
        i = int(np.argmax(ex))
        rv = relvar(ex)
        keep = np.delete(ex, i)
        rvj = relvar(keep)
        n = 1 << v
        rows.append((v, rv, rvj))
        print(f"  {v:>2} {'even' if v%2==0 else 'odd':>6} {len(ps):>4} {rv:>8.3f} "
              f"{ex.max()/ex.mean():>9.2f} {rvj:>15.3f} {rv/rvj if rvj>0 else float('nan'):>12.2f} "
              f"{ps[i]:>10} {v2(ps[i]-1):>8} {ps[i]/n**2:>7.3f}")

    print()
    print("="*104)
    print("(M2/M3) DOES Exc CORRELATE WITH v_2(p-1) OR WITH DENSITY p/n^2 ?")
    print("="*104)
    print(f"  {'v':>2} {'corr(Exc, v2(p-1))':>19} {'corr(Exc, p/n^2)':>17} "
          f"{'mean Exc | v2=v':>16} {'mean Exc | v2>v':>16}")
    for v in sorted(S):
        ps, ex = S[v]
        n = 1 << v
        vv = np.array([v2(int(p)-1) for p in ps], float)
        dd = np.array([p/n**2 for p in ps], float)
        c1 = np.corrcoef(ex, vv)[0, 1] if vv.std() > 0 else float('nan')
        c2 = np.corrcoef(ex, dd)[0, 1]
        m_eq = ex[vv == v].mean() if (vv == v).any() else float('nan')
        m_gt = ex[vv > v].mean() if (vv > v).any() else float('nan')
        print(f"  {v:>2} {c1:>19.3f} {c2:>17.3f} {m_eq:>16.1f} {m_gt:>16.1f}")

    print()
    print("="*104)
    print("(JOB 3) SEPARATE SUBSEQUENCE FITS   relvar ~ 2^{beta v} = n^{beta}")
    print("="*104)
    full = {v: rv for v, rv, _ in rows}
    if ex9 is not None:
        full[9] = relvar(ex9)
    else:
        full[9] = 1.020     # measured, 54% coverage, control-validated
    for label, vv in (("even", [v for v in sorted(full) if v % 2 == 0]),
                      ("odd", [v for v in sorted(full) if v % 2 == 1]),
                      ("all", sorted(full))):
        xs = np.array(vv, float); ys = np.log2([full[v] for v in vv])
        A = np.vstack([xs, np.ones(len(xs))]).T
        beta, ic = np.linalg.lstsq(A, ys, rcond=None)[0]
        pred = A @ np.array([beta, ic])
        resid = float(np.abs(pred-ys).max())
        print(f"  {label:>4} v={vv}  relvar={[round(full[v],3) for v in vv]}  "
              f"beta={beta:+.3f}  (relvar ~ n^{beta:+.3f})  max|resid|(log2)={resid:.3f}")
    print()
    print("  parity gap: mean log2(relvar) even - odd = "
          f"{np.mean([math.log2(full[v]) for v in full if v%2==0]) - np.mean([math.log2(full[v]) for v in full if v%2==1]):+.3f}"
          "  (i.e. even/odd ratio = "
          f"{2**(np.mean([math.log2(full[v]) for v in full if v%2==0]) - np.mean([math.log2(full[v]) for v in full if v%2==1])):.2f}x)")


if __name__ == "__main__":
    main()

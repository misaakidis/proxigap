"""
Pin the first-cohomological-stratum exponent (follow-up to
verify_monodromy_w2_crosscheck.py). The pointwise log(max)/log(p) estimator is
biased by the constant (if max = C p^e then log(max)/log(p) = e + log C/log p).
The unbiased object is the SLOPE of a log-log regression across a fixed-d series.

We fit two aggregates of |F_3| over the non-paired sum-resonant k=3 twist tuples:
  max   -- the largest twist-isotypic weight (the conceptual object)
  rms   -- sqrt(mean |F_3|^2) over the class (smoother; # tuples fixed for fixed d)
Claim: slope ~ 5/2 (one sqrt below Weil p^3, above naive p^2). Also fit the
paired class (should be slope 4) and confirm non-sum-resonant ~ 0 as a guard.
"""
import itertools, math
import numpy as np
from verify_monodromy_w2_crosscheck import compute_T

def aggregates(p, d):
    T, s = compute_T(p, d)
    triples = list(itertools.product(range(d), repeat=3))
    Prod = {J: (T[J[0]] * T[J[1]] * T[J[2]]) for J in triples}
    inv_p2 = 1.0 / p**2
    np_vals, paired_vals, nonres = [], [], 0.0
    for J in triples:
        sJ = sum(J) % d; mJ = tuple(sorted(J))
        for Jp in triples:
            aF = abs(inv_p2 * np.vdot(Prod[Jp], Prod[J]))
            if (sum(Jp) % d) != sJ:
                nonres = max(nonres, aF)
            elif tuple(sorted(Jp)) == mJ:
                paired_vals.append(aF)
            else:
                np_vals.append(aF)
    np_arr = np.array(np_vals); pd_arr = np.array(paired_vals)
    return dict(p=p, s=s, nonres=nonres,
                np_max=np_arr.max(), np_rms=math.sqrt((np_arr**2).mean()),
                pd_max=pd_arr.max())

def regress(ps, ys):
    return float(np.polyfit(np.log(ps), np.log(ys), 1)[0])

if __name__ == "__main__":
    # d = 2 series (s = (p-1)/2), any odd prime; largest subgroup = cleanest Gauss sums.
    primes = [41, 53, 61, 73, 89, 101, 113, 137, 157, 181, 197, 229, 257, 281, 313]
    rows = [aggregates(p, 2) for p in primes]
    print(f"{'p':>5} {'np_max':>11} {'np_rms':>11} {'pd_max/p^4':>11} {'nonres':>9}")
    for r in rows:
        print(f"{r['p']:>5} {r['np_max']:>11.3e} {r['np_rms']:>11.3e} "
              f"{r['pd_max']/r['p']**4:>11.4f} {r['nonres']:>9.1e}")
    ps = np.array([r['p'] for r in rows], float)
    print("\nLog-log regression SLOPES (d=2 series):")
    print(f"  non-paired sum-resonant  max : {regress(ps, [r['np_max'] for r in rows]):.4f}  (claim 2.5)")
    print(f"  non-paired sum-resonant  rms : {regress(ps, [r['np_rms'] for r in rows]):.4f}  (claim 2.5)")
    print(f"  paired                   max : {regress(ps, [r['pd_max'] for r in rows]):.4f}  (claim 4.0)")
    # tail-only fit (drop small p to reduce finite-size bias)
    tail = [r for r in rows if r['p'] >= 100]
    pst = np.array([r['p'] for r in tail], float)
    print(f"\n  tail (p>=100) non-paired max slope : {regress(pst, [r['np_max'] for r in tail]):.4f}")
    print(f"  tail (p>=100) non-paired rms slope : {regress(pst, [r['np_rms'] for r in tail]):.4f}")

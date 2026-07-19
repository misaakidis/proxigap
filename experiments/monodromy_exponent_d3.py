"""d=3 (GENERIC Kummer-twist, not degenerate d=2 Salie) exponent fit."""
import itertools, math
import numpy as np
from verify_monodromy_w2_crosscheck import compute_T

def aggregates(p, d):
    T, s = compute_T(p, d)
    triples = list(itertools.product(range(d), repeat=3))
    Prod = {J: (T[J[0]] * T[J[1]] * T[J[2]]) for J in triples}
    inv = 1.0 / p**2
    npv, pdv, nonres = [], [], 0.0
    for J in triples:
        sJ = sum(J) % d; mJ = tuple(sorted(J))
        for Jp in triples:
            aF = abs(inv * np.vdot(Prod[Jp], Prod[J]))
            if (sum(Jp) % d) != sJ: nonres = max(nonres, aF)
            elif tuple(sorted(Jp)) == mJ: pdv.append(aF)
            else: npv.append(aF)
    a = np.array(npv)
    return dict(p=p, s=s, np_max=a.max(), np_rms=math.sqrt((a**2).mean()),
                pd=max(pdv), nonres=nonres)

reg = lambda ps, ys: float(np.polyfit(np.log(ps), np.log(ys), 1)[0])
# primes = 1 mod 3
primes = [43,61,73,79,97,103,109,127,139,151,157,163,181,193,199,223,229,241]
rows = [aggregates(p, 3) for p in primes]
print(f"{'p':>5} {'s':>4} {'np_max':>11} {'np_rms':>11} {'pd/p^4':>8} {'nonres':>9}")
for r in rows:
    print(f"{r['p']:>5} {r['s']:>4} {r['np_max']:>11.3e} {r['np_rms']:>11.3e} "
          f"{r['pd']/r['p']**4:>8.4f} {r['nonres']:>9.1e}")
ps = np.array([r['p'] for r in rows], float)
print(f"\nd=3 GENERIC slopes:  np_max {reg(ps,[r['np_max'] for r in rows]):.4f}  "
      f"np_rms {reg(ps,[r['np_rms'] for r in rows]):.4f}  pd {reg(ps,[r['pd'] for r in rows]):.4f}  (claims 2.5/2.5/4.0)")
tail=[r for r in rows if r['p']>=120]; pst=np.array([r['p'] for r in tail],float)
print(f"tail p>=120:  np_max {reg(pst,[r['np_max'] for r in tail]):.4f}  np_rms {reg(pst,[r['np_rms'] for r in tail]):.4f}")

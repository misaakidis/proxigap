"""Prime part of the pencil census: accidental excess vs the glass prediction (no fitting).

For each t: pairs_t = ordered vertex pairs with |E cap E'| = t; X_t(p) = sum over ordered pairs of (V - 2), i.e.
sum_V V(V-1)(V-2) n_V. Accidental excess A_t(p) = X_t(p) - X_t(inf), inf = two large primes (must agree: char 0).
Glass predicts A_t(p) ~ pairs_t * lambda_t(p), lambda_t = C(N - 2e + t, L) p^{-(L-1)}: ratio A/(pairs*lambda) ~ 1.
Also reports max V of the accidental part vs the characteristic-0 maximum.
usage: python3 glass.py N e p1 p2 ...  (last two primes are the characteristic-0 references)
"""
import sys
from math import comb
from pencils import run

N, e = int(sys.argv[1]), int(sys.argv[2])
ps = list(map(int, sys.argv[3:]))
res = {p: run(N, e, p) for p in ps}
inf1, inf2 = res[ps[-2]], res[ps[-1]]
for t in range(e):
    a, b = inf1.get(t, {}), inf2.get(t, {})
    assert {v: round(c, 6) for v, c in a.items()} == {v: round(c, 6) for v, c in b.items()}, ("char-0 references disagree", t, a, b)
for t in range(e - 1):
    L = e - t
    ref = inf1.get(t, {})
    pairs = sum(v * (v - 1) * c for v, c in ref.items())
    X0 = sum(v * (v - 1) * (v - 2) * c for v, c in ref.items())
    vmax0 = max(ref) if ref else 0
    print(f"N={N} e={e} t={t} L={L}: char-0 profile {dict(sorted((v, round(c)) for v, c in ref.items()))}, ordered pairs {pairs:.0f}")
    for p in ps[:-2]:
        d = res[p].get(t, {})
        X = sum(v * (v - 1) * (v - 2) * c for v, c in d.items())
        lam = comb(N - 2 * e + t, L) * p ** (-(L - 1))
        acc = {v: round(c - ref.get(v, 0)) for v, c in sorted(d.items()) if round(c - ref.get(v, 0))}
        vacc = max([v for v, c in acc.items() if c > 0], default=0)
        ratio = (X - X0) / (pairs * lam) if lam > 0 else float('nan')
        print(f"   p={p:>6}  A/(pairs*lambda)={ratio:7.3f}  pairs*lambda={pairs*lam:10.3g}  accidental V-shift {acc}  max accidental V={vacc} (char-0 max {vmax0})")

"""Direct construction of pinhole lines from the challenge law (no forcing).

Locator of a pinhole configuration at scale M: R(X) Q_P(X^M), R the residual (degree rho), Q_P monic of degree q in the
coset images y = x^M.  With t_m = sum_l R_l s_{m+l} (m = 0..D-1-rho) the a Hankel conditions are
M(lam)_{j,k} = t_{j+Mk}(lam), j < a, k <= q.  Choose a residue j0 that occurs once among 0..a-1 mod M (possible iff
a <= 2M - 1), set t_m = 0 for m != j0 mod M and random values on m = j0 mod M (independently for u and v), solve s from t
(plus a random element of Pi_R).  Prediction: every configuration P of q cosets avoiding the cosets of R is bad at
lam(P) = - l_u.Q_P / l_v.Q_P, so the line has at least C(N/M - #cosets(R), q) bad challenges (distinct when the law is
injective); CA never.  Reports exact bad counts, CA, and how many bad supports are pinhole configurations.
usage: python3 construct.py N M a q rho p lines seed [j0]
"""
import sys, itertools, random
from math import comb
import numpy as np

N, Mg, a, q, rho, p, LINES, SEED = map(int, sys.argv[1:9])
e = Mg * q + rho; D = e + a
residues = [j % Mg for j in range(a)]
uniq = [j for j in range(a) if residues.count(j % Mg) == 1]
J0 = int(sys.argv[9]) if len(sys.argv) > 9 else (uniq[-1] if uniq else None)
sys.argv = [sys.argv[0], str(N), str(D), str(a), str(p), '1', str(SEED)]
exec(open(__file__.replace('construct.py', 'adv.py')).read().split("print(f\"N={N}")[0])
step = N // Mg


def coset_of(i):
    return i % step


def build(R):
    Rc = locator(R)                                   # coefficients R_l, length rho+1
    L = D - rho
    T = np.zeros((L, D), dtype=object)
    for m in range(L):
        for l in range(rho + 1):
            T[m, m + l] = Rc[l]
    out = []
    for _ in range(2):
        t = [0] * L
        for m in range(L):
            if m % Mg == J0 % Mg:
                t[m] = rng.randrange(p)
        # solve T s = t mod p: T is upper-triangular-banded with leading coefficient R_rho = 1 at column m + rho
        s = [0] * D
        for i in range(rho):
            s[i] = rng.randrange(p)                       # free part (Pi_R direction)
        for m in range(L):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out[0], out[1]


print(f"N={N} M={Mg} a={a} q={q} rho={rho} e={e} D={D} p={p} j0={J0} (unique residues {uniq})", flush=True)
if J0 is None:
    print("  no residue occurs once: no full family at this scale (a >= 2M)"); sys.exit()
for t in range(LINES):
    R = tuple(sorted(rng.sample(range(N), rho)))
    free_cosets = step - len({coset_of(i) for i in R})
    pred = comb(free_cosets, q)
    su, sv = build(R)
    b = bad(su, sv)
    if b is None:
        print(f"  line {t}: CA (predicted family {pred})"); continue
    sup = [subs[k] for ks in b.values() for k in ks]
    def is_pin(S):
        rest = set(S) - set(R)
        return set(R) <= set(S) and all(all(((x + step * u) % N) in rest for u in range(Mg)) for x in rest)
    npin = sum(1 for S in sup if is_pin(S))
    print(f"  line {t}: bad challenges {len(b)}, predicted family {pred}; bad supports {len(sup)}, pinhole {npin}",
          flush=True)

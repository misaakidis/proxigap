"""Birth test on pinhole (law) lines. For each bad challenge: its level = max over its bad supports E of the largest
M' | N such that E contains a full mu_{M'}-coset (M' = 1: pair-free, i.e. 'born in the pair-free layer').
Prediction of the inductive picture: law challenges are inherited at the line's scale M; anything else is born at level 1."""
import sys, random
from math import comb
ADV = "/home/marios/source/proxigap/notes/o026_scripts/foldkernel_20261123/adv/"
N, Mg, a, q, rho, p, LINES, SEED = map(int, sys.argv[1:9])
e = Mg * q + rho; D = e + a
residues = [j % Mg for j in range(a)]
uniq = [j for j in range(a) if residues.count(j % Mg) == 1]
J0 = uniq[-1] if uniq else None
sys.argv = [sys.argv[0], str(N), str(D), str(a), str(p), '1', str(SEED)]
exec(open(ADV + "adv.py").read().split("print(f\"N={N}")[0])
step = N // Mg
def build(R):
    Rc = locator(R); Lm = D - rho; out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % Mg == J0 % Mg else 0 for m in range(Lm)]
        s = [0] * D
        for i in range(rho): s[i] = rng.randrange(p)
        for m in range(Lm):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out
def depth(S):
    S = set(S); best = 1; Mp = 2
    while Mp <= N:
        st = N // Mp
        if any(all(((x + st * u) % N) in S for u in range(Mp)) for x in S): best = Mp
        else: break
        Mp *= 2
    return best
def is_pin(S, R):
    rest = set(S) - set(R)
    return set(R) <= set(S) and all(all(((x + step * u) % N) in rest for u in range(Mg)) for x in rest)
print(f"(N,M,a,q,rho)=({N},{Mg},{a},{q},{rho}) e={e} D={D} j0={J0}")
for t in range(LINES):
    R = tuple(sorted(rng.sample(range(N), rho)))
    pred = comb(step - len({i % step for i in R}), q)
    su, sv = build(R); b = bad(su, sv)
    if b is None: print("  CA"); continue
    lev = {}; law = 0; born_nonlaw = 0
    for lam, ks in b.items():
        L_ = max(depth(subs[k]) for k in ks)
        lev[L_] = lev.get(L_, 0) + 1
        if any(is_pin(subs[k], R) for k in ks): law += 1
        elif L_ == 1: born_nonlaw += 1
    print(f"  line {t}: challenges {len(b)} (law family {law}, predicted {pred}); by level {dict(sorted(lev.items()))}; non-law born in pair-free layer {born_nonlaw}")

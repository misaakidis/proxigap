# Off-diagonal avg log-gcd probe (Sage)
# Run: nix develop -c sage notes/verify_offdiag_sage.sage
#
# Mirrors notes/verify_pair_vanishing.py using CyclotomicField norms.
# Restricted to s=8,16 by default (same as the Python sanity check).

from itertools import combinations, combinations_with_replacement
import math

def is_forced(exps, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (exps[a] - exps[b]) % s == s // 2 and (exps[c] - exps[d]) % s == s // 2:
            return True
    return False

def canon_orbit(exps, s):
    best = None
    units = [u for u in range(1, s) if gcd(Integer(u), Integer(s)) == 1]
    for u in units:
        scaled = [(u * e) % s for e in exps]
        for shift in range(s):
            key = tuple(sorted((t + shift) % s for t in scaled))
            if best is None or key < best:
                best = key
    return best

def analyze(s):
    K.<z> = CyclotomicField(s)
    by_orb = {}
    for exps in combinations_with_replacement(range(s), 4):
        if is_forced(exps, s):
            continue
        alpha = sum(z**e for e in exps)
        N = ZZ(alpha.norm()).abs()
        if N == 0:
            continue
        orb = canon_orbit(exps, s)
        by_orb[orb] = N
    logs = []
    shared = set()
    for (_o1, N1), (_o2, N2) in combinations(by_orb.items(), 2):
        g = gcd(N1, N2)
        D = Integer(1)
        for p, v in list(factor(Integer(g))):
            if Integer(p) % s == 1:
                D *= Integer(p)**v
                shared.add(Integer(p))
        if D > 1:
            logs.append(math.log(float(D)))
    n_orb = len(by_orb)
    n_pairs = n_orb * (n_orb - 1) // 2
    print(f"=== s={s} ===")
    print(f"orbits={n_orb} pairs={n_pairs} share={len(logs)} "
          f"frac={float(len(logs)/n_pairs) if n_pairs else 0.0:.6f}")
    if logs:
        logs.sort()
        mean = sum(logs) / len(logs)
        med = logs[len(logs)//2]
        print(f"log gcd_1(s): mean={mean:.4f} median={med:.4f} max={logs[-1]:.4f}")
        print(f"shared p≡1(s): {sorted(shared)}")
    else:
        print("no off-diagonal p≡1(s) factors")
    return n_orb, logs

for s in (8, 16):
    analyze(s)

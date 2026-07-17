"""Checks (ii)+(iii) for the A.5.3* recalibration.

(ii) s=32 resonant pair at p=32993 (> X_TZ): are P_tau, P_{v*tau'} coprime in Q[x]
     for every unit v (pure modular accident), or do they share a char-0 factor
     (algebraic resonance)?  Also verify the mod-p alignment (Lemma A.5.3.3).
(iii) Level-set profile of d(p) = #orbits whose norm p divides, for p == 1 (mod s),
     split at X_TZ = s^{12/5}.  Chebyshev slack check: is sum d(p)^2 ~ max*sum or
     does it collapse at d>=2?

Reuses the conventions of notes/verify_pair_vanishing.py.
"""
from __future__ import annotations

import itertools
import math
import sys
from collections import defaultdict

import sympy as sp

x = sp.symbols("x")


def is_forced_weight4(exps, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (exps[a] - exps[b]) % s == s // 2 and (exps[c] - exps[d]) % s == s // 2:
            return True
    return False


def canon_orbit(exps, s):
    best = None
    units = [u for u in range(1, s) if math.gcd(u, s) == 1]
    for u in units:
        scaled = [(u * e) % s for e in exps]
        for shift in range(s):
            key = tuple(sorted((t + shift) % s for t in scaled))
            if best is None or key < best:
                best = key
    return best


def exact_norm(exps, s):
    f = sum(x**e for e in exps)
    return abs(int(sp.resultant(sp.cyclotomic_poly(s, x), f)))


def build_orbits(s):
    orbs = {}
    for exps in itertools.combinations_with_replacement(range(s), 4):
        if is_forced_weight4(exps, s):
            continue
        orb = canon_orbit(exps, s)
        if orb not in orbs:
            orbs[orb] = None
    # norms (drop the zero-norm = complex-vanishing orbits, should be none non-forced)
    out = {}
    for orb in orbs:
        N = exact_norm(orb, s)
        if N != 0:
            out[orb] = N
    return out


def incidence(s, by_orb):
    """prime (==1 mod s) -> list of orbits whose norm it divides."""
    inc = defaultdict(list)
    for orb, N in by_orb.items():
        for p in sp.factorint(N):
            if p % s == 1:
                inc[p].append(orb)
    return inc


def level_sets(s, inc):
    X = float(s) ** (12 / 5)
    for label, sel in (("p<=X", lambda p: p <= X), ("p>X", lambda p: p > X)):
        ds = sorted((len(v) for p, v in inc.items() if sel(p)), reverse=True)
        n = len(ds)
        sum_d = sum(ds)
        sum_d2 = sum(d * d for d in ds)
        prof = {j: sum(1 for d in ds if d >= j) for j in (1, 2, 3, 4, 5)}
        top = ds[:8]
        print(
            f"  [{label}] #primes={n} sum_d={sum_d} sum_d2={sum_d2} "
            f"max_d={ds[0] if ds else 0} profile(#p with d>=j)={prof} top={top}"
        )
        if ds:
            print(
                f"          Chebyshev max*sum={ds[0]*sum_d}  actual sum_d2={sum_d2} "
                f"  ratio={sum_d2/(ds[0]*sum_d):.3f}"
            )


def resonant_pairs(s, inc):
    X = float(s) ** (12 / 5)
    return {p: v for p, v in inc.items() if p > X and len(v) >= 2}


def gcd_scan(s, o1, o2, p):
    """gcd(P_o1, P_{v*o2}) over Q for all units v; and mod-p alignment."""
    P1 = sp.Poly(sum(x**e for e in o1), x)
    units = [u for u in range(1, s) if math.gcd(u, s) == 1]
    nontrivial = []
    for v in units:
        o2v = tuple(sorted((v * e) % s for e in o2))
        P2 = sp.Poly(sum(x**e for e in o2v), x)
        g = sp.gcd(P1, P2)
        # ignore trivial x^k content
        g = sp.Poly(g, x)
        gg = sp.Poly(sp.cancel(g.as_expr() / x ** min(m[0] for m in g.monoms())), x) if g.degree() > 0 else g
        if gg.degree() > 0:
            nontrivial.append((v, sp.factor(gg.as_expr())))
    print(f"  Q[x]-gcd scan over {len(units)} units: "
          f"{'ALL COPRIME (pure modular accident)' if not nontrivial else nontrivial}")

    # mod-p alignment: roots of order exactly s for each polynomial
    Fp_roots = []
    g0 = sp.primitive_root(p)
    w = pow(g0, (p - 1) // s, p)  # order s
    assert pow(w, s, p) == 1 and pow(w, s // 2, p) != 1
    prim = [pow(w, j, p) for j in range(s) if math.gcd(j, s) == 1]
    for o in (o1, o2):
        roots = [j for j in range(s) if math.gcd(j, s) == 1
                 and sum(pow(pow(w, j, p), e, p) for e in o) % p == 0]
        Fp_roots.append(roots)
        print(f"  orbit {o}: primitive-s roots mod {p} at w^j, j in {roots}")
    if Fp_roots[0] and Fp_roots[1]:
        j1, j2 = Fp_roots[0][0], Fp_roots[1][0]
        # relative twist v with alignment: o2 vanishes at w^{j2} <=> (j2/j1)-twist
        v_align = (j2 * pow(j1, -1, s)) % s
        print(f"  alignment check: both vanish at a common omega after twist v={v_align} (Lemma A.5.3.3 shape)")


def main(ss):
    for s in ss:
        X = float(s) ** (12 / 5)
        by_orb = build_orbits(s)
        inc = incidence(s, by_orb)
        print(f"s={s}: X_TZ={X:.0f} orbits={len(by_orb)} good_primes={len(inc)}")
        level_sets(s, inc)
        res = resonant_pairs(s, inc)
        if not res:
            print("  no resonant pairs above X_TZ")
        for p, orbs in sorted(res.items()):
            print(f"  RESONANT prime p={p} (> X_TZ), orbits={orbs}")
            for o1, o2 in itertools.combinations(orbs, 2):
                print(f"  pair {o1} vs {o2}: N1={by_orb[o1]} N2={by_orb[o2]}")
                gcd_scan(s, o1, o2, p)
        sys.stdout.flush()


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [16, 32])

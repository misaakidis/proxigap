"""Exhaustive unit-resonance census R(s) for s = 16, 32, 64.

Strict resonance alpha' = u * pi^k * sigma_t(alpha) forces
odd(N') = odd(N) (since N(pi) = 2, N(u) = +-1).  So:
  1. group orbits by odd part of the norm  ->  candidate pairs;
  2. exact associate test over all twists t (mutual integrality in
     Z[zeta_s], power basis) on candidates only;
  3. classify tail (p > X_TZ) coincidence pairs: strict-resonant /
     cofactor (norm ratio has an odd part) / accident.
Outputs R_strict(s), class histogram, family structure, refined V split.
"""
from __future__ import annotations

import math
import sys
import time
from collections import defaultdict
from itertools import combinations

import sympy as sp
from sympy import QQ, Poly, gcdex

x = sp.symbols("x")


def is_forced(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


def orbits(s):
    units = list(range(1, s, 2))
    reps = set()
    for a in range(s):
        for b in range(a, s):
            for c in range(b, s):
                e = (0, a, b, c)
                if is_forced(e, s):
                    continue
                best = None
                for u in units:
                    sc = [(u * t) % s for t in e]
                    for t in sc:
                        key = tuple(sorted((v - t) % s for v in sc))
                        if best is None or key < best:
                            best = key
                reps.add(best)
    return sorted(reps)


class Ring:
    def __init__(self, s):
        self.s = s
        self.Phi = Poly(sp.cyclotomic_poly(s, x), x, domain=QQ)
        self.pi = Poly(1 - x, x, domain=QQ)
        self.pi_inv = self.inv(self.pi)

    def of(self, exps):
        return Poly(sum(x**k for k in exps), x, domain=QQ) % self.Phi

    def mul(self, a, b):
        return (a * b) % self.Phi

    def inv(self, a):
        g, h, d = gcdex(a, self.Phi)
        return Poly(g / d.LC(), x, domain=QQ) % self.Phi

    @staticmethod
    def integral(a):
        return all(c.q == 1 for c in a.all_coeffs())

    def associate_twist(self, e1, e2, k):
        """exists t, unit u with alpha_{e2} = u pi^k sigma_t(alpha_{e1})?"""
        a2 = self.of(e2)
        for t in range(1, self.s, 2):
            target = self.of(tuple((v * t) % self.s for v in e1))
            piw = self.pi if k >= 0 else self.pi_inv
            for _ in range(abs(k)):
                target = self.mul(target, piw)
            beta = self.mul(a2, self.inv(target))
            if self.integral(beta) and self.integral(self.inv(beta)):
                return t
        return None


def analyze(s):
    t0 = time.time()
    X = float(s) ** (12 / 5)
    R = Ring(s)
    by_orb = {}
    for e in orbits(s):
        N = abs(int(sp.resultant(R.Phi.as_expr(), sum(x**k for k in e))))
        if N:
            by_orb[e] = N
    # odd-part classes
    classes = defaultdict(list)
    for e, N in by_orb.items():
        odd = N >> ((N & -N).bit_length() - 1)
        classes[odd].append(e)
    sizes = sorted((len(v) for v in classes.values() if len(v) >= 2),
                   reverse=True)
    n_smooth = len(classes.get(1, []))
    cands = [(o, e1, e2) for o, v in classes.items() if len(v) >= 2 and o > 1
             for e1, e2 in combinations(sorted(v), 2)]
    print(f"s={s}: orbits={len(by_orb)} odd-classes(>=2)={len(sizes)} "
          f"sizes={sizes[:12]} 2-smooth-orbits={n_smooth} "
          f"candidate_pairs(odd>1)={len(cands)}")

    # exact associate test on candidates
    res_pairs = []
    for odd, e1, e2 in cands:
        N1, N2 = by_orb[e1], by_orb[e2]
        k = ((N2 & -N2).bit_length()) - ((N1 & -N1).bit_length())
        t = R.associate_twist(e1, e2, k)
        if t is not None:
            res_pairs.append((e1, e2, k, t, odd))
    print(f"  R_strict({s}) = {len(res_pairs)} unit-resonant orbit pairs "
          f"(of {len(cands)} equal-odd-part candidates)  "
          f"[{time.time()-t0:.0f}s]")

    # families: connected components of the resonance graph
    parent = {}

    def find(a):
        while parent.get(a, a) != a:
            parent[a] = parent.get(parent[a], parent[a])
            a = parent[a]
        return a

    for e1, e2, *_ in res_pairs:
        ra, rb = find(e1), find(e2)
        if ra != rb:
            parent[ra] = rb
    comp = defaultdict(list)
    for e1, e2, *_ in res_pairs:
        comp[find(e1)]  # touch
    members = defaultdict(set)
    for e1, e2, *_ in res_pairs:
        members[find(e1)].update([e1, e2])
    csizes = sorted((len(v) for v in members.values()), reverse=True)
    print(f"  resonance classes: {len(members)} components, sizes={csizes}")

    # classify tail coincidence pairs
    inc = defaultdict(dict)
    for e, N in by_orb.items():
        for p, v in sp.factorint(N).items():
            if p % s == 1 and p > X:
                inc[p][e] = v
    resset = {frozenset((a, b)) for a, b, *_ in res_pairs}
    n_res = n_cof = n_acc = 0
    for p, o in sorted(inc.items()):
        if len(o) < 2:
            continue
        for e1, e2 in combinations(sorted(o), 2):
            if frozenset((e1, e2)) in resset:
                n_res += 1
            else:
                N1, N2 = by_orb[e1], by_orb[e2]
                g = math.gcd(N1, N2)
                r1, r2 = N1 // g, N2 // g
                cof = (r1 * r2) >> (((r1 * r2) & -(r1 * r2)).bit_length() - 1)
                if cof > 1:
                    n_cof += 1
                    print(f"    COFACTOR pair at p={p}: {e1}({N1}) vs "
                          f"{e2}({N2}) odd-cofactor={cof}")
                else:
                    n_acc += 1
                    print(f"    NON-RESONANT equal-odd pair at p={p}: "
                          f"{e1}({N1}) vs {e2}({N2})  <-- accident?")
    print(f"  tail coincidence pairs: strict-resonant={n_res} "
          f"cofactor={n_cof} unexplained={n_acc}")
    r_tail = 0
    for e1, e2, k, t, odd in res_pairs:
        if any(p > X and p % s == 1 for p in sp.factorint(odd)):
            r_tail += 1
    print(f"  R_tail({s}) = {r_tail} resonant pairs whose odd part has a "
          f"good prime > X_TZ")
    if res_pairs and s <= 64:
        fams = defaultdict(int)
        for e1, e2, k, t, odd in res_pairs:
            fams[k] += 1
        print(f"  k-histogram of resonances: {dict(sorted(fams.items()))}")
    sys.stdout.flush()
    return res_pairs


if __name__ == "__main__":
    for s in [int(a) for a in sys.argv[1:]] or [16, 32, 64]:
        analyze(s)

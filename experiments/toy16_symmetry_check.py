"""Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 2): the census symmetry reduction is exact.

200 random binomial pencils (not orbit representatives) are counted directly and compared with their orbit representative under
rotation x -> zeta^r x (s_j -> zeta^{-rj} s_j), inversion (s_j -> s_{9-j}), Galois zeta -> zeta^c and scaling: the characteristic-0
counts must agree, and the 8 counts at p must agree as multisets (Galois permutes the primes above p).
Usage: python3 toy16_symmetry_check.py        (about 2 minutes)
"""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = sys.argv[:1]
import toy16_census as C  # noqa: E402

rng = random.Random(7)


def canon(su, sw):
    def norm(terms):
        terms = sorted(terms)
        base = terms[0][1]
        return tuple((j, (e - base) % 16) for j, e in terms)
    best = None
    for r in range(16):
        for rev in (0, 1):
            for c in range(1, 16, 2):
                img = []
                for s in (su, sw):
                    terms = [(j, (c * e - r * j) % 16) for j, e in s]
                    if rev:
                        terms = [(9 - j, e) for j, e in terms]
                    img.append(norm(terms))
                key = tuple(img)
                best = key if best is None or key < best else best
    return [list(best[0]), list(best[1])]


sig = {a: C.sigma_table(8 - a)[1] for a in range(2, 8)}
checked = 0
for _ in range(200):
    def rand_syn():
        if rng.random() < 0.3:
            return [(rng.randrange(1, 9), rng.randrange(16))]
        i, j = sorted(rng.sample(range(1, 9), 2))
        return [(i, rng.randrange(16)), (j, rng.randrange(16))]
    su, sw = rand_syn(), rand_syn()
    if sorted(j for j, _ in su) == sorted(j for j, _ in sw) and len(su) == 1:
        continue
    cu, cw = canon(su, sw)
    for a in range(2, 8):
        r1 = C.census(sig[a], su, sw, a, 8 - a)
        r2 = C.census(sig[a], cu, cw, a, 8 - a)
        assert r1["lam0"] == r2["lam0"] and r1["sets0"] == r2["sets0"], (su, sw, a, r1, r2)
        assert sorted(r1["lamp"]) == sorted(r2["lamp"]), (su, sw, a, r1["lamp"], r2["lamp"])
    checked += 1
print(f"symmetry reduction exact on {checked} random binomial pencils x 6 rungs (char 0 and the 8 primes above p)")

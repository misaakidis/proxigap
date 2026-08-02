#!/usr/bin/env python3
r"""
tree_percolation_of_conflicts.py
================================
THE ULTRAMETRIC SPACE IS A BINARY TREE, so the percolation question is the one geometry
where percolation is EXACT rather than numerical -- the Bethe / branching-process case.

THE TREE.  mu_n with n = 2^v carries the subgroup chain mu_n > mu_{n/2} > ... > 1.  Level
j is the set of 2^j cosets of mu_{n/2^j}; the leaves are the n points; the ultrametric
distance between two points is set by the level at which they separate.  Concretely, in
exponent coordinates r in Z/n, two points share a node at level j iff their exponents
agree modulo 2^j.  THIS IS THE FRI/STARK FOLDING TOWER, one level per fold.

THE QUESTION.  Where do the conflicts sit in that tree?  A conflict is a nonzero vector
c in Lambda_1 = {c in Z^{n/2} : sum_r c_r zeta_n^r == 0 mod p}; the minimal ones are the
nuclei of the sporadic sector.  Define the OCCUPATION PROFILE of a support S:

    o_j(S) = # of level-j nodes that S meets,     o_0 = 1,  o_v = |S|

and the EFFECTIVE BRANCHING NUMBER  beta_j = o_{j+1}/o_j.  On a binary tree the tree's
own branching number is 2, so:

    beta_j = 2  -- the support splits at every node, spreading maximally (supercritical)
    beta_j = 1 -- the support rides a single lineage, confined to one subtree (critical/
                  subcritical, i.e. the conflicts DO NOT percolate across the tree)

The branching-process comparison makes this quantitative: a support that behaved like
i.i.d. percolation at density q would have expected occupation (2q)^j, so the measured
geometric-mean branching beta_bar is 2q_eff and THE PERCOLATION THRESHOLD q = 1/2
CORRESPONDS TO beta_bar = 1.  So beta_bar > 1 means the conflicts spread through the tree
and beta_bar < 1 is impossible for a nonempty support -- the real comparison is against
the RANDOM BASELINE: what beta_bar would a uniformly random support of the same size give?

    beta measured  >  beta random   ==>  conflicts SPREAD more than chance
    beta measured  <  beta random   ==>  conflicts are CONFINED to few subtrees

The corpus's ultrametric question ("does the ultrametric space point to where the
conflicts end up?") is exactly this comparison, and the earlier finding that conflicts
concentrate in a band toward the border predicts CONFINEMENT.

WHAT IS MEASURED.  Exact.  All minimal vectors of Lambda_1, found by increasing squared
norm with square-partition placement (no box assumption), at n = 16, 32, 64 over the
standard windows p = 1 mod n in [n^2, 4n^2].  Note the coordinates: Lambda_1 lives in
Z^{n/2} after the antipodal reduction, so the tree here has n/2 leaves and depth
v = log2(n/2).  The random baseline is computed EXACTLY by averaging over all supports of
the same size, not by sampling, wherever C(n/2, s) is small enough, else by 20000 draws.

BIT-GAIN ON harith: ZERO.
"""
import itertools, json, math, os, random, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def square_partitions(t):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(cur[:]); return
        v = min(mx, int(math.isqrt(rem)))
        while v >= 1:
            rec(rem - v * v, v, cur + [v]); v -= 1
    rec(t, int(math.isqrt(t)), [])
    return out


def _placements(D, groups):
    def rec(remaining, gi, pos, val):
        if gi == len(groups):
            yield pos, val; return
        v, mult = groups[gi]
        for comb in itertools.combinations(remaining, mult):
            rest = [x for x in remaining if x not in comb]
            yield from rec(rest, gi + 1, pos + list(comb), val + [v] * mult)
    yield from rec(list(range(D)), 0, [], [])


def minimal_vectors(p, z, D, tmax=8):
    """All shortest nonzero vectors of Lambda_1, exact, by increasing squared norm."""
    Z = np.array([pow(z, r, p) for r in range(D)], dtype=np.int64)
    for t in range(1, tmax + 1):
        found = []
        for pat in square_partitions(t):
            s_ = len(pat)
            if s_ > D: continue
            groups = [(v, len(list(g))) for v, g in itertools.groupby(pat)]
            sg = np.array(list(itertools.product((1, -1), repeat=s_ - 1)), dtype=np.int64)
            sg = np.hstack([np.ones((len(sg), 1), dtype=np.int64), sg])
            if len(groups) == 1 and groups[0][0] == 1:
                P = np.array(list(itertools.combinations(range(D), s_)), dtype=np.int64)
                base = Z[P]
            else:
                PP, VV = [], []
                for pos, val in _placements(D, groups):
                    PP.append(pos); VV.append(val)
                if not PP: continue
                P = np.array(PP, dtype=np.int64); V = np.array(VV, dtype=np.int64)
                base = Z[P] * V
            CH = max(1, 3_000_000 // max(1, len(sg)))
            for a in range(0, len(P), CH):
                tot = (base[a:a + CH] @ sg.T) % p
                ii, jj = np.nonzero(tot == 0)
                for i, j in zip(ii, jj):
                    found.append(sorted(int(x) for x in P[a + i]))
        if found:
            uniq = sorted({tuple(f) for f in found})
            return t, uniq
    return None, []


def profile(support, D):
    """o_j = number of level-j nodes met, for j = 0..log2 D.  Two exponents share a
    level-j node iff they agree mod 2^j."""
    v = int(math.log2(D))
    return [len({r % (2 ** j) for r in support}) for j in range(v + 1)]


def random_profile(s, D, trials=20000, seed=0):
    v = int(math.log2(D))
    tot = math.comb(D, s)
    acc = np.zeros(v + 1)
    if tot <= trials:
        for S in itertools.combinations(range(D), s):
            acc += profile(S, D)
        return acc / tot, tot
    rng = random.Random(seed)
    for _ in range(trials):
        acc += profile(rng.sample(range(D), s), D)
    return acc / trials, trials


def geo_branch(prof):
    """DO NOT USE AS A SHAPE STATISTIC.  The geometric mean of the consecutive ratios
    o_{j+1}/o_j TELESCOPES to (o_v/o_0)^{1/v} = |S|^{1/v}, which depends only on the
    support SIZE and carries no information about where the support sits in the tree.
    Kept only to record the trap: measuring it against a random baseline of the same
    size returns exactly 1.0000 by construction, at every prime, which is what first
    flagged the error."""
    r = []
    for a, b in zip(prof, prof[1:]):
        if a > 0: r.append(b / a)
    return float(np.exp(np.mean(np.log(r)))) if r else float("nan")


def shape_excess(prof, rnd):
    """The non-telescoping statistic.  Compare the profile LEVEL BY LEVEL against the
    random baseline of the same support size.  Levels 0 and v are forced (o_0 = 1 and
    o_v = |S| for any support with distinct coordinates), so only 1 <= j <= v-1 carry
    shape.  Returns (per-level ratios, their mean over the informative levels).
    ratio < 1 at level j means the support meets FEWER level-j nodes than chance, i.e.
    it is CONFINED to fewer subtrees."""
    v = len(prof) - 1
    rs = [prof[j] / rnd[j] for j in range(1, v) if rnd[j] > 0]
    return rs, (float(np.mean(rs)) if rs else float("nan"))


def main():
    print(__doc__)
    out = []
    for n in (16, 32, 64):
        D = n // 2
        v = int(math.log2(D))
        W = [q for q in range(n * n, 4 * n * n + 1) if q % n == 1 and isprime(q)]
        print("=" * 112)
        print(f"n = {n}   Lambda_1 in Z^{D}   tree depth v = {v}   "
              f"{len(W)} primes in [{n*n}, {4*n*n}]")
        print("=" * 112)
        print(f"{'p':>6} {'lam^2':>6} {'#sup':>5} {'profile o_0..o_v':>28} "
              f"{'o_j / rand, 1<=j<v':>22} {'mean':>8} {'verdict':>10}")
        agg = []
        for p in W:
            z = pow(primitive_root(p), (p - 1) // n, p)
            assert len({pow(z, j, p) for j in range(n)}) == n
            t, sups = minimal_vectors(p, z, D)
            if t is None: continue
            # average the profile over all minimal supports at this prime
            pr = np.mean([profile(S, D) for S in sups], axis=0)
            s = len(sups[0])
            rnd, _ = random_profile(s, D)
            perlv, ratio = shape_excess(list(pr), list(rnd))
            bm = geo_branch(list(pr))
            verdict = "CONFINED" if ratio < 0.98 else ("spread" if ratio > 1.02 else "= chance")
            print(f"{p:>6} {t:>6} {len(sups):>5} "
                  f"{np.array2string(pr, precision=2, separator=',')[:28]:>28} "
                  f"{np.array2string(np.array(perlv), precision=3, separator=',')[:22]:>22} "
                  f"{ratio:>8.4f} {verdict:>10}")
            agg.append(dict(n=n, p=p, lam2=t, nsup=len(sups), s=s,
                            prof=[float(x) for x in pr], rand=[float(x) for x in rnd],
                            beta_telescoping=bm, perlevel=perlv, ratio=ratio))
            sys.stdout.flush()
        if agg:
            rs = [a["ratio"] for a in agg]
            print(f"\n  shape excess o_j/rand (mean over 1<=j<v): min {min(rs):.4f}  "
                  f"mean {np.mean(rs):.4f}  max {max(rs):.4f}")
            print(f"  CONFINED (<0.98): {sum(1 for r in rs if r<0.98)}/{len(rs)}   "
                  f"chance: {sum(1 for r in rs if 0.98<=r<=1.02)}   "
                  f"spread (>1.02): {sum(1 for r in rs if r>1.02)}")
            print(f"  (the telescoping geometric-mean branching, recorded but NOT a shape "
                  f"statistic, ranges [{min(a['beta_telescoping'] for a in agg):.3f}, "
                  f"{max(a['beta_telescoping'] for a in agg):.3f}])")
        out.extend(agg)

    print()
    print("=" * 112)
    print("BRANCHING-PROCESS READING.  beta = 2q_eff, so the percolation threshold q = 1/2")
    print("is beta = 1.  A nonempty support always has beta >= 1, so the tree threshold is")
    print("never the binding constraint; the informative comparison is against chance.")
    with open(os.path.join(HERE, "tree_percolation_of_conflicts.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("wrote tree_percolation_of_conflicts.json")


if __name__ == "__main__":
    main()

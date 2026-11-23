"""Analyse rich16.log: coset structure and dihedral symmetry of the bad supports of rich vs baseline lines.
N = 16, e = 2: a support is a pair {i, j} of exponents (domain point w^i). Ratio order = N / gcd(N, j - i).
"""
import sys, itertools, re
from math import gcd
from collections import Counter, defaultdict

N = 16
pairs = list(itertools.combinations(range(N), 2))
background = Counter(N // gcd(N, j - i) for i, j in pairs)


def stabilizer(pset):
    """Elements of D_N (rotations r_t: i -> i+t, reflections s_t: i -> t-i) preserving the set of pairs."""
    st = []
    for t in range(N):
        for kind in ('r', 's'):
            f = (lambda x, t=t: (x + t) % N) if kind == 'r' else (lambda x, t=t: (t - x) % N)
            img = {tuple(sorted((f(i), f(j)))) for i, j in pset}
            if img == pset:
                st.append(f"{kind}{t}")
    return st


def main(path):
    rich = []; base = []
    for line in open(path):
        if not line.startswith('LINE') or 'pts=' not in line or not line.rstrip().endswith(';'):
            continue
        bad = int(re.search(r'bad=(\d+)', line).group(1))
        pts = re.search(r'pts=(.*)$', line).group(1).strip().rstrip(';').split(';')
        chord_pairs = set(); curve_pts = 0; multi = 0
        for pt in pts:
            if not pt:
                continue
            z, sets = pt.split(':')
            idx = [int(x) for x in sets.split('.') if x]
            if len(idx) >= 3:
                curve_pts += 1          # a curve point nu(x) lies on N-1 chords
                continue
            if len(idx) == 2:
                multi += 1
            for k in idx:
                chord_pairs.add(pairs[k])
        rec = (bad, chord_pairs, curve_pts, multi)
        (rich if bad >= 9 else base).append(rec)
    for name, recs in (('rich (>=9)', rich), ('baseline (3..5, sampled)', base)):
        orders = Counter(); stabs = Counter(); n = len(recs)
        for bad, ps, cp, mu in recs:
            for i, j in ps:
                orders[N // gcd(N, j - i)] += 1
            stabs[len(stabilizer(ps))] += 1
        tot = sum(orders.values())
        print(f"{name}: lines={n}")
        print("  ratio-order distribution of bad pairs (observed fraction vs background fraction):")
        for o in sorted(background):
            print(f"    order {o:2d}: {orders[o] / max(tot,1):.3f}  vs  {background[o] / len(pairs):.3f}")
        print(f"  |stabilizer in D_{N}| distribution: {dict(sorted(stabs.items()))}")
        cps = Counter(r[2] for r in recs); mus = Counter(r[3] for r in recs)
        print(f"  curve points per line: {dict(sorted(cps.items()))}; points on two chords: {dict(sorted(mus.items()))}")
    # show a few rich lines
    for bad, ps, cp, mu in rich[:6]:
        print(f"  example bad={bad}: pairs={sorted(ps)} stab={stabilizer(ps)}")


if __name__ == '__main__':
    main(sys.argv[1])


# ---- challenge-side test: stabilizer of the bad set Z in PGL_2(F_p) ----
P = 97
INF = P


def mob(g, z):
    a, b, c, d = g
    if z == INF:
        return INF if c == 0 else a * pow(c, P - 2, P) % P
    num = (a * z + b) % P; den = (c * z + d) % P
    return INF if den == 0 else num * pow(den, P - 2, P) % P


def mobius_from(z3, w3):
    """Unique g with g(z_i) = w_i (projective points, INF allowed) via cross-ratio normal forms."""
    def to01inf(z):  # matrix sending z1,z2,z3 -> 0,1,inf
        z1, z2, z3_ = z
        def col(x):
            return (1, 0) if x == INF else (x, 1)
        # g(x) = ((x - z1)(z2 - z3)) / ((x - z3)(z2 - z1)) in homogeneous form
        import itertools
        # build 2x2 via solving: use generic formula with homogeneous coordinates
        (x1, y1), (x2, y2), (x3, y3) = col(z1), col(z2), col(z3_)
        # rows: [y1, -x1] and [y3, -x3] scaled so that g(z2) = 1
        k1 = (y1 * x2 - x1 * y2) % P; k3 = (y3 * x2 - x3 * y2) % P
        # g = diag scale: numerator coeffs (y1, -x1)*k3, denominator (y3, -x3)*k1
        return (y1 * k3 % P, (-x1 * k3) % P, y3 * k1 % P, (-x3 * k1) % P)
    A = to01inf(z3); B = to01inf(w3)
    # g = B^{-1} A
    a, b, c, d = B
    det = (a * d - b * c) % P
    inv = pow(det, P - 2, P)
    Binv = (d * inv % P, (-b) * inv % P, (-c) * inv % P, a * inv % P)
    a1, b1, c1, d1 = Binv; a2, b2, c2, d2 = A
    return ((a1 * a2 + b1 * c2) % P, (a1 * b2 + b1 * d2) % P, (c1 * a2 + d1 * c2) % P, (c1 * b2 + d1 * d2) % P)


def stab_order(Z):
    Z = list(Z); S = set(Z)
    if len(Z) < 3:
        return None
    base = Z[:3]; count = 0; orders = []
    import itertools
    for w3 in itertools.permutations(Z, 3):
        g = mobius_from(tuple(base), w3)
        if all(mob(g, z) in S for z in Z):
            count += 1
            # order of g acting on Z (as a permutation)
            perm = {z: mob(g, z) for z in Z}
            o = 1; cur = dict(perm)
            while any(cur[z] != z for z in Z):
                cur = {z: perm[cur[z]] for z in Z}; o += 1
            orders.append(o)
    return count, sorted(orders)


def challenge_side(path):
    import random as _r
    rows = []
    for line in open(path):
        if not line.startswith('LINE') or 'pts=' not in line or not line.rstrip().endswith(';'):
            continue
        bad = int(re.search(r'bad=(\d+)', line).group(1))
        pts = re.search(r'pts=(.*)$', line).group(1).strip().rstrip(';').split(';')
        Z = set()
        for pt in pts:
            if pt:
                z = int(pt.split(':')[0]); Z.add(INF if z == -1 else z)
        rows.append((bad, Z))
    rich = [r for r in rows if r[0] >= 9]; base = [r for r in rows if r[0] < 9]
    for name, rs in (('rich', rich), ('baseline', base[:200])):
        stats = Counter()
        for bad, Z in rs:
            st = stab_order(Z)
            stats[st[0] if st else None] += 1
        print(f"[challenge side] {name}: lines={len(rs)} |Stab_PGL2(Z)| distribution: {dict(sorted(stats.items(), key=lambda x: (x[0] is None, x[0])))}")
    rng = _r.Random(3); stats = Counter()
    for _ in range(200):
        Z = set(rng.sample(range(P + 1), 10)); st = stab_order(Z); stats[st[0]] += 1
    print(f"[challenge side] random 10-subsets of P^1(F_97): |Stab| distribution: {dict(sorted(stats.items()))}")
    for bad, Z in rich[:5]:
        print(f"  rich example bad={bad} Z={sorted(Z)} stab={stab_order(Z)}")


if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'challenge':
    challenge_side(sys.argv[1])
